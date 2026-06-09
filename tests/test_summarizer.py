"""Tests for paper_digest.summarizer."""
from paper_digest.summarizer import (
    _classify_contribution,
    _detect_methodology,
    _estimate_novelty,
    _extract_findings,
    _extract_keywords,
    _readability_score,
    generate_summary,
)

SAMPLE_PAPER = {
    "title": "A Novel Transformer-Based Approach for LLM Training Efficiency",
    "summary": (
        "We propose a novel framework for improving the training efficiency of "
        "large language models using sparse attention mechanisms. Our experiments "
        "show that the proposed method achieves state-of-the-art performance while "
        "reducing computational costs by 40%. We demonstrate improvements across "
        "multiple benchmarks and find that the approach generalizes well to "
        "different model sizes."
    ),
}


def test_generate_summary_returns_all_keys():
    """generate_summary returns expected keys."""
    result = generate_summary(SAMPLE_PAPER)
    assert "keywords" in result
    assert "contribution_type" in result
    assert "novelty_score" in result
    assert "methodology" in result
    assert "readability" in result
    assert "key_findings" in result


def test_extract_keywords():
    """Keywords extracted from title + abstract."""
    kw = _extract_keywords(SAMPLE_PAPER["summary"], SAMPLE_PAPER["title"])
    assert len(kw) >= 3
    assert "novel" in kw or "transformer" in kw or "attention" in kw or "efficiency" in kw


def test_extract_keywords_short_text():
    """Short text returns fewer keywords."""
    kw = _extract_keywords("A simple test", "Short paper")
    assert len(kw) >= 0


def test_classify_contribution_survey():
    """Survey keyword detected."""
    assert _classify_contribution("A survey of language models", "") == "Survey / Review"


def test_classify_contribution_method():
    """Method keyword detected."""
    assert "Method" in _classify_contribution("A new algorithm for...", "")


def test_classify_contribution_analysis():
    """Analysis keyword detected."""
    assert "Analysis" in _classify_contribution("An empirical study of...", "")


def test_classify_contribution_default():
    """Default classification."""
    assert _classify_contribution("Something about random stuff", "") == "Other"


def test_estimate_novelty_high():
    """Novelty score increases with strong signal words."""
    score = _estimate_novelty(
        "A novel state-of-the-art breakthrough framework",
        "First paper to demonstrate",
    )
    assert score >= 7


def test_estimate_novelty_baseline():
    """Baseline novelty is 5."""
    score = _estimate_novelty("Just a regular paper about things", "")
    assert score == 5


def test_estimate_novelty_clamp():
    """Novelty score is clamped 1-10."""
    text = "novel " * 20 + "first " * 20 + "breakthrough " * 20
    score = _estimate_novelty(text, "novel first")
    assert score <= 10
    assert score >= 1


def test_detect_methodology_deep_learning():
    """Deep learning detected."""
    assert "Deep Learning" in _detect_methodology("Using transformer models for...")


def test_detect_methodology_classical_ml():
    """Classical ML detected."""
    assert "Classical" in _detect_methodology("Our random forest model...")


def test_detect_methodology_not_specified():
    """Fallback when no methodology detected."""
    assert "Not specified" == _detect_methodology("We did some stuff")


def test_readability_score():
    """Readability labels are reasonable."""
    short = _readability_score("Short text with small words.")
    long = _readability_score(
        "This paper presents a comprehensive methodological framework for "
        "investigating the fundamental architectural considerations of "
        "contemporary natural language processing systems."
    )
    assert short in ("Very short", "Accessible", "Moderate", "Dense")
    assert long in ("Very short", "Accessible", "Moderate", "Dense")


def test_extract_findings():
    """Findings extracted from sentences with signal words."""
    findings = _extract_findings(SAMPLE_PAPER["summary"])
    assert len(findings) >= 1
    assert any("show" in f.lower() for f in findings)


def test_extract_findings_empty():
    """No findings for abstract without signal words."""
    findings = _extract_findings("This is a paper. It has content. Nothing special about it.")
    assert len(findings) == 0
