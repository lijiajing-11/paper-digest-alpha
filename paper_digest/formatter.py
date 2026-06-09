"""Terminal output (rich) and Markdown export formatters."""

from datetime import datetime
from typing import Any

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()


def print_digest(papers: list[dict[str, Any]], topic: str) -> None:
    """Print a rich-formatted digest of papers to the terminal."""
    console.print()
    console.print(
        Panel(
            f"[bold cyan]📄 paper-digest[/] — [yellow]{topic}[/] — "
            f"[white]{len(papers)} papers[/]",
            border_style="cyan",
        )
    )
    console.print()

    table = Table(box=box.ROUNDED, show_header=False, pad_edge=False)
    table.add_column(style="dim", width=3)
    table.add_column(ratio=1)

    for i, paper in enumerate(papers, 1):
        title = paper.get("title", "Untitled")
        authors = _format_authors(paper.get("authors", []))
        summary = paper.get("summary", "")
        published = _format_date(paper.get("published", ""))
        arxiv_id = paper.get("id", "")
        relevance = paper.get("_relevance", 0)
        cats = ", ".join(paper.get("categories", [])[:3])

        content = Text()
        content.append(f"{title}\n", style="bold white")
        content.append(f"  {authors}\n", style="italic green")
        content.append(f"  📅 {published}  ", style="cyan")
        content.append(f"📎 {arxiv_id}", style="blue")
        if relevance:
            content.append(f"  🔥 {relevance:.2f}", style="yellow")
        content.append(f"\n  🏷 {cats}" if cats else "", style="magenta")
        text = summary[:250].strip()
        content.append(
            f"\n\n  {text}..." if len(summary) > 250 else f"\n\n  {summary.strip()}"
        )
        summary_info = paper.get("_summary", {})
        if summary_info:
            parts: list[str] = []
            if ct := summary_info.get("contribution_type", ""):
                parts.append(f"🔬 {ct}")
            ns = summary_info.get("novelty_score")
            if ns is not None:
                parts.append(f"🆕 {ns}/10")
            kws = summary_info.get("keywords", [])
            if kws:
                parts.append(f"🏷 {', '.join(kws[:3])}")
            if parts:
                content.append(f"\n  {' · '.join(parts)}", style="dim cyan")
        content.append("\n")

        table.add_row(f"{i}.", content)

    console.print(table)
    console.print()


def export_markdown(papers: list[dict[str, Any]], topic: str) -> str:
    """Export digest as Markdown string."""
    lines = [
        f"# 📄 paper-digest: {topic}",
        "",
        f"> Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"> **{len(papers)} papers**",
        "",
        "---",
        "",
    ]

    for i, paper in enumerate(papers, 1):
        title = paper.get("title", "Untitled")
        authors = _format_authors_md(paper.get("authors", []))
        published = _format_date(paper.get("published", ""))
        arxiv_id = paper.get("id", "")
        summary = paper.get("summary", "")
        relevance = paper.get("_relevance", 0)
        summary_info = paper.get("_summary", {})

        lines.append(f"## {i}. {title}")
        lines.append("")
        lines.append(f"**Authors:** {authors}")
        lines.append(f"**Published:** {published}  |  **arXiv:** `{arxiv_id}`")
        if relevance:
            lines.append(f"**Relevance:** {relevance:.2f}")
        lines.append("")
        lines.append(f"{summary[:500].strip()}...")
        lines.append("")

        if summary_info:
            kw = ", ".join(summary_info.get("keywords", []))
            if kw:
                lines.append(f"*Keywords: {kw}*")
            ct = summary_info.get("contribution_type", "")
            if ct:
                lines.append(f"*Type: {ct}*")
            lines.append("")

        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def _format_authors(authors: list[str]) -> str:
    if not authors:
        return "Unknown"
    if len(authors) <= 3:
        return ", ".join(authors)
    return f"{authors[0]}, {authors[1]}, {authors[2]}, et al."


def _format_authors_md(authors: list[str]) -> str:
    if not authors:
        return "Unknown"
    if len(authors) <= 3:
        return ", ".join(authors)
    return f"{authors[0]}, *et al.* ({len(authors)} authors)"


def _format_date(date_str: str) -> str:
    if not date_str:
        return "Unknown"
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        return date_str[:10]


def print_single_paper(paper: dict[str, Any]) -> None:
    """Print full details of a single paper in a rich panel."""
    console.print()
    title = paper.get("title", "Untitled")
    authors = _format_authors(paper.get("authors", []))
    published = _format_date(paper.get("published", ""))
    arxiv_id = paper.get("id", "")
    cats = ", ".join(paper.get("categories", []))
    summary = paper.get("summary", "")
    summary_info = paper.get("_summary", {})
    relevance = paper.get("_relevance", 0)

    header = Text()
    header.append(f"{title}\n", style="bold white")
    header.append(f"{authors}\n", style="italic green")
    header.append(f"📅 {published}  ", style="cyan")
    header.append(f"📎 {arxiv_id}", style="blue")
    if relevance:
        header.append(f"  🔥 {relevance:.2f}", style="yellow")
    if cats:
        header.append(f"\n🏷 {cats}", style="magenta")

    console.print(Panel(header, border_style="cyan", title="📄 Paper Details"))
    console.print()

    if summary:
        console.print("[bold cyan]Abstract[/]")
        console.print(f"{summary.strip()}")
        console.print()

    if summary_info:
        summary_text = Text()
        if summary_info.get("keywords"):
            kw = ", ".join(summary_info["keywords"])
            summary_text.append("🔑 Keywords: ", style="bold")
            summary_text.append(f"{kw}\n", style="yellow")
        if summary_info.get("contribution_type"):
            ct = summary_info["contribution_type"]
            summary_text.append("🔬 Type: ", style="bold")
            summary_text.append(f"{ct}\n", style="green")
        if "novelty_score" in summary_info:
            ns = summary_info["novelty_score"]
            summary_text.append("💡 Novelty: ", style="bold")
            summary_text.append(f"{ns}/10\n", style="cyan")
        if summary_info.get("methodology"):
            mt = summary_info["methodology"]
            summary_text.append("🛠️ Methodology: ", style="bold")
            summary_text.append(f"{mt}\n", style="blue")
        if summary_info.get("readability"):
            rb = summary_info["readability"]
            summary_text.append("📖 Readability: ", style="bold")
            summary_text.append(f"{rb}\n", style="magenta")
        if summary_info.get("key_findings"):
            findings = summary_info["key_findings"]
            summary_text.append("✨ Key Findings:\n", style="bold")
            for f in findings[:5]:
                summary_text.append(f"  • {f}\n", style="white")

        if summary_text.plain:
            console.print(Panel(summary_text, border_style="green", title="📊 Summary"))
            console.print()
