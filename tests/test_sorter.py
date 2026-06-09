"""Tests for paper_digest.sorter."""
from paper_digest.sorter import _idf, _tf, _tokenize, sort_by_relevance


def test_tokenize():
    """Tokenization removes stopwords and short words."""
    tokens = _tokenize("The new model for large language processing")
    assert "the" not in tokens
    assert "new" not in tokens
    assert "model" in tokens
    assert "language" in tokens
    assert "processing" in tokens


def test_tokenize_empty():
    """Empty string returns empty list."""
    assert _tokenize("") == []


def test_tf():
    """Term frequency counts correctly."""
    tokens = ["model", "language", "model", "processing"]
    tf = _tf(tokens)
    assert tf["model"] == 2
    assert tf["language"] == 1


def test_idf():
    """IDF computed correctly across documents (rarer terms score higher)."""
    docs = [
        ["model", "language"],
        ["model", "processing"],
        ["language", "data"],
    ]
    idf = _idf(docs)
    assert idf["data"] > idf["model"]  # data appears in 1/3, model in 2/3
    assert idf["processing"] > 0


def test_sort_by_relevance_ranks_topic_higher():
    """Papers matching the topic keyword rank higher."""
    papers = [
        {"title": "Random Paper About Cooking", "summary": "Pasta and recipes..."},
        {"title": "LLM Training with Transformers", "summary": "Large language model training..."},
        {"title": "Unrelated Chemistry", "summary": "Molecules and reactions..."},
    ]
    results = sort_by_relevance(papers, "LLM training")
    assert results[0]["title"] == "LLM Training with Transformers"
    assert results[0]["_relevance"] > results[1]["_relevance"]


def test_sort_by_relevance_top_n():
    """top_n limits returned papers."""
    papers = [
        {"title": "A", "summary": "llm related content here"},
        {"title": "B", "summary": "more llm content"},
        {"title": "C", "summary": "even more llm stuff"},
    ]
    results = sort_by_relevance(papers, "llm", top_n=2)
    assert len(results) == 2


def test_sort_by_relevance_empty_topic():
    """Empty topic returns papers unchanged with score 0."""
    papers = [
        {"title": "Paper A", "summary": "Content A"},
        {"title": "Paper B", "summary": "Content B"},
    ]
    results = sort_by_relevance(papers, "")
    assert len(results) == 2
    assert all(p["_relevance"] == 0.0 for p in results)


def test_sort_by_relevance_empty_papers():
    """Empty paper list returns empty."""
    assert sort_by_relevance([], "LLM") == []
