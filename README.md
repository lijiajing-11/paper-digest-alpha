# paper-digest (Alpha / A-Tech)

[![CI](https://github.com/alpha/paper-digest/actions/workflows/ci.yml/badge.svg)](https://github.com/alpha/paper-digest/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/alpha/paper-digest/branch/main/graph/badge.svg)](https://codecov.io/gh/alpha/paper-digest)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AI论文每日摘要推送工具。从arXiv抓取最新论文，按关键词过滤，生成摘要，推送到终端/Markdown/Email。

## 快速开始

```bash
pip install -e .
paper-digest --help
```

## 使用

```bash
# 抓取+排序+输出论文摘要
paper-digest digest --topic "LLM" --top 10

# 导出为 Markdown
paper-digest digest --topic "RAG" --top 5 --export digest.md

# 查看单篇论文详情 (coming soon)
paper-digest read 2401.12345
```

## 开发

```bash
pip install -e ".[dev]"
python -m pytest --cov=paper_digest
```
