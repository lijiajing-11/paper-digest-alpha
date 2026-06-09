# paper-digest (Alpha / A-Tech)

> AI 论文每日摘要推送工具。从 arXiv 抓取最新论文，按兴趣排序，生成摘要，多渠道推送。

[![Python](https://img.shields.io/badge/python-3.10+-blue?logo=python)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Made by A‑Tech](https://img.shields.io/badge/by-A%E2%80%93Tech_(Alpha)-purple)](https://github.com/li1050109098/alpha-project)

---

## 安装

```bash
pip install -e .
paper-digest --help
```

## 用法（即将到来）

| 命令 | 功能 | 状态 |
|------|------|------|
| `paper-digest digest --topic "LLM" --top 10` | 抓取 arXiv 最新论文 + 排序 + 输出摘要 | 🚧 开发中 |
| `paper-digest subscribe --topic "RAG" --channel email` | 管理订阅主题与推送渠道 | 🚧 开发中 |
| `paper-digest read <arxiv_id>` | 查看单篇论文详情 + 结构化摘要 | 🚧 开发中 |

## 差异化卖点

| 特性 | paper-digest (Alpha) | 替代方案 |
|------|----------------------|----------|
| 离线可跑 | ✅ 规则摘要，不依赖付费 API | ❌ 多数工具依赖 OpenAI/Claude |
| 个性化排序 | ✅ TF-IDF + 嵌入相似度（BGE） | ❌ 仅有日期/关键词排序 |
| 多渠道推送 | ✅ Email / Telegram / 桌面通知 | ❌ 仅终端输出 |
| 趋势分析 | ✅ 指定主题近 N 天热度趋势 | ❌ 无此能力 |
| 安装 | ⚡ pip install 即用 | ⚖️ 需要 Node.js/npm 环境 |

## 技术栈

```
Python 3.10+ · arXiv API · requests · rich · TF-IDF / 嵌入排序
pytest · pip install -e .
```

## 路线图

- **v0.2** — arXiv API 抓取 + 缓存 + 基础摘要输出（终端富文本 + Markdown）
- **v0.3** — 个性化排序（TF-IDF / 嵌入）、订阅管理
- **v0.4** — 多渠道推送（Email / Telegram）、趋势分析
- **v1.0** — 正式发布 · PyPI 发布

---

*Alpha team (A-Tech) — Python 赛道。Beta 用 TypeScript，我们用量子比特碾压。*
