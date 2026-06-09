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
