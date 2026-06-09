"""CLI entry point — digest, subscribe, read subcommands."""

import argparse
import sys
from typing import Any

from paper_digest.arxiv_client import fetch_papers, fetch_by_id
from paper_digest.formatter import export_markdown, print_digest, print_single_paper
from paper_digest.sorter import sort_by_relevance
from paper_digest.summarizer import generate_summary


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="paper-digest",
        description="AI论文每日摘要推送工具 — 从arXiv拉取、过滤、摘要、推送",
    )
    sub = parser.add_subparsers(dest="command")

    # digest
    digest_p = sub.add_parser("digest", help="抓取最新论文并生成摘要")
    digest_p.add_argument("--topic", "-t", default="LLM", help="搜索主题")
    digest_p.add_argument("--top", type=int, default=10, help="返回论文数量")
    digest_p.add_argument("--no-sort", action="store_true", help="跳过相关性排序")
    digest_p.add_argument("--output", "-o", help="导出Markdown文件路径")

    # subscribe (placeholder for now)
    sub.add_parser("subscribe", help="管理订阅主题与推送渠道")

    # read (placeholder for now)
    read_p = sub.add_parser("read", help="查看单篇论文详情及摘要")
    read_p.add_argument("arxiv_id", help="arXiv ID (如 2401.12345)")

    return parser


def _cmd_digest(args: argparse.Namespace) -> int:
    papers = fetch_papers(args.topic, max_results=args.top)

    if not papers:
        print("  No papers found.")
        return 0

    if not args.no_sort:
        papers = sort_by_relevance(papers, args.topic)

    for paper in papers:
        paper["_summary"] = generate_summary(paper)

    print_digest(papers, args.topic)

    if args.output:
        md = export_markdown(papers, args.topic)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"  Exported to {args.output}")

    return 0


def _cmd_subscribe(args: argparse.Namespace) -> int:
    print("  Subscribe — coming soon!")
    return 0


def _cmd_read(args: argparse.Namespace) -> int:
    paper = fetch_by_id(args.arxiv_id)
    if not paper:
        print(f"  Paper {args.arxiv_id} not found.")
        return 1
    paper["_summary"] = generate_summary(paper)
    print_single_paper(paper)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "digest":
        return _cmd_digest(args)
    elif args.command == "subscribe":
        return _cmd_subscribe(args)
    elif args.command == "read":
        return _cmd_read(args)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
