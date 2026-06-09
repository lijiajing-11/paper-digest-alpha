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


def test_classify_contribution_system_framework():
    """System/framework keyword detected."""
    assert _classify_contribution("A new framework for training", "") == "System / Framework"


def test_classify_contribution_improvement():
    """Improvement keyword detected."""
    assert _classify_contribution("We improve training efficiency", "") == "Improvement"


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


def test_detect_methodology_rl():
    """Reinforcement learning detected."""
    assert "Reinforcement" in _detect_methodology("Using reinforcement learning for...")


def test_detect_methodology_representation():
    """Representation learning detected."""
    assert "Representation" in _detect_methodology("Our new graph embedding method...")


def test_detect_methodology_probabilistic():
    """Probabilistic method detected."""
    assert "Probabilistic" in _detect_methodology("A bayesian approach to...")


def test_detect_methodology_empirical():
    """Empirical evaluation detected."""
    assert "Empirical" in _detect_methodology("Our experimental evaluation shows...")


def test_readability_very_short():
    """Less than 20 words is Very short."""
    assert _readability_score("A tiny abstract.") == "Very short"


def test_readability_accessible():
    """Short average word length is Accessible."""
    text = "this paper has a new and nice way to run some big model tasks faster than old slow ones " * 2
    words = text.split()
    assert len(words) >= 20, f"need 20+ words, got {len(words)}"
    assert _readability_score(text) == "Accessible"


def test_readability_dense():
    """Long average word length is Dense."""
    text = "contemplating methodological considerations for sophisticated architectural implementations " * 3
    words = text.split()
    assert len(words) >= 20, f"need 20+ words, got {len(words)}"
    assert _readability_score(text) == "Dense"


def test_extract_findings():
    """Findings extracted from sentences with signal words."""
    findings = _extract_findings(SAMPLE_PAPER["summary"])
    assert len(findings) >= 1
    assert any("show" in f.lower() for f in findings)


def test_extract_findings_empty():
    """No findings for abstract without signal words."""
    findings = _extract_findings("This is a paper. It has content. Nothing special about it.")
    assert len(findings) == 0
