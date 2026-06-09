"""Rule-based summarizer — generates structured summaries from arXiv abstracts.

No LLM dependency. Uses text statistics and keyword extraction."""

import re
from typing import Any

# Common stopwords for keyword extraction
_STOPWORDS = {
    "the", "a", "an", "of", "in", "to", "for", "and", "is", "are",
    "that", "this", "we", "our", "it", "with", "on", "as", "by",
    "at", "from", "or", "be", "been", "has", "have", "do", "does",
    "but", "not", "what", "which", "who", "whom", "where", "when",
    "how", "all", "each", "their", "its", "they", "these", "those",
}


def generate_summary(paper: dict[str, Any]) -> dict[str, Any]:
    """Generate a structured summary from a paper dict.

    Returns dict with: keywords, contribution_type, novelty_score,
    methodology, key_findings, readability.
    """
    summary = paper.get("summary", "")
    title = paper.get("title", "")

    keywords = _extract_keywords(summary, title)
    contribution_type = _classify_contribution(summary, title)
    novelty_score = _estimate_novelty(summary, title)
    methodology = _detect_methodology(summary)
    readability = _readability_score(summary)

    return {
        "keywords": keywords,
        "contribution_type": contribution_type,
        "novelty_score": novelty_score,
        "methodology": methodology,
        "readability": readability,
        "key_findings": _extract_findings(summary),
    }


def _extract_keywords(abstract: str, title: str, top_n: int = 5) -> list[str]:
    """Extract top keywords from abstract + title using term frequency."""
    text = (title + " " + abstract).lower()
    words = re.findall(r"[a-z][a-z0-9-]{2,}", text)
    freq: dict[str, int] = {}
    for w in words:
        if w not in _STOPWORDS and len(w) > 2:
            freq[w] = freq.get(w, 0) + 1

    sorted_words = sorted(freq.items(), key=lambda x: -x[1])
    return [w for w, _ in sorted_words[:top_n]]


def _classify_contribution(abstract: str, title: str) -> str:
    """Classify the type of contribution."""
    text = (title + " " + abstract).lower()
    if any(w in text for w in ["survey", "review", "overview", "taxonomy"]):
        return "Survey / Review"
    if any(w in text for w in ["benchmark", "dataset", "corpus"]):
        return "Dataset / Benchmark"
    if any(w in text for w in ["framework", "system", "platform", "tool"]):
        return "System / Framework"
    if any(w in text for w in ["method", "approach", "algorithm", "technique"]):
        return "Method / Algorithm"
    if any(w in text for w in ["improve", "enhance", "boost", "better"]):
        return "Improvement"
    if any(w in text for w in ["analysis", "study", "investigat", "empirical"]):
        return "Analysis / Study"
    return "Other"


def _estimate_novelty(abstract: str, title: str) -> int:
    """Estimate novelty score 1-10 based on signal words."""
    text = (title + " " + abstract).lower()
    score = 5  # baseline

    # Positive signals
    strong = ["novel", "first", "state-of-the-art", "sota", "breakthrough",
              "state of the art", "new framework", "new approach"]
    mild = ["improve", "enhance", "propose", "introduce", "demonstrate"]

    for w in strong:
        if w in text:
            score += 1
    for w in mild:
        if w in text:
            score += 0.5

    return min(10, max(1, int(round(score))))


def _detect_methodology(abstract: str) -> str:
    """Detect the methodology used."""
    text = abstract.lower()
    if any(w in text for w in ["transformer", "attention", "bert", "gpt",
                               "neural network", "deep learning", "llm"]):
        return "Deep Learning"
    if any(w in text for w in ["reinforcement learning", "rl"]):
        return "Reinforcement Learning"
    if any(w in text for w in ["svm", "random forest", "gradient boosting",
                               "logistic regression"]):
        return "Classical ML"
    if any(w in text for w in ["graph", "embedding", "representation"]):
        return "Representation Learning"
    if any(w in text for w in ["bayesian", "probabilistic", "gaussian"]):
        return "Probabilistic"
    if any(w in text for w in ["experiment", "evaluation", "metric"]):
        return "Empirical Evaluation"
    return "Not specified"


def _readability_score(abstract: str) -> str:
    """Compute a simple readability label."""
    words = abstract.split()
    if len(words) < 20:
        return "Very short"
    avg_len = sum(len(w.strip(".,!?;:")) for w in words) / len(words)
    if avg_len < 5:
        return "Accessible"
    if avg_len < 6.5:
        return "Moderate"
    return "Dense"


def _extract_findings(abstract: str) -> list[str]:
    """Extract potential key findings as bullet points."""
    sentences = re.split(r"[.!?]\s+", abstract)
    findings = []
    for s in sentences:
        lower = s.lower().strip()
        if any(w in lower for w in ["show", "demonstrate", "achieve", "outperform",
                                     "improve", "result", "find", "indicate"]):
            if len(s.split()) > 8:
                findings.append(s.strip())
    return findings[:3]
