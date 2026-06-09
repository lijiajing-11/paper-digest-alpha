<div align="center">

# 📄 paper-digest

**Your daily arXiv companion — zero cost, zero cloud dependency, zero friction.**

从 arXiv 抓取最新论文、按兴趣 TF-IDF 排序、结构化摘要、终端一键输出。

[![CI](https://github.com/alpha/paper-digest/actions/workflows/ci.yml/badge.svg)](https://github.com/alpha/paper-digest/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/alpha/paper-digest/branch/main/graph/badge.svg)](https://codecov.io/gh/alpha/paper-digest)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Tests](https://img.shields.io/badge/tests-71%20passing-brightgreen)

**No LLM required. No API keys. No monthly bills.**  
Rules-based summarization that runs on your machine, offline-capable once cached.

</div>

---

## ✨ Features

| Capability | Status |
|---|---|
| 📡 arXiv API 抓取（retry + 本地缓存，1h TTL） | ✅ |
| 🎯 TF-IDF 相关性排序（手写实现，零依赖） | ✅ |
| 📝 规则摘要（关键词提取、贡献分类、新颖度评分） | ✅ |
| 🖥️ 终端富文本输出（rich 表格） | ✅ |
| 📄 Markdown 导出（`--output digest.md`） | ✅ |
| 📬 订阅管理（email / Telegram / 桌面通知） | 🚧 |
| 🔍 `read <arxiv_id>` 单篇详情（全文摘要 + 结构化分析） | ✅ |
| 🤖 LLM 增强摘要（Ollama / API） | 🗺️ |
| 📊 主题趋势分析 | 🗺️ |

---

## 🚀 安装

```bash
pip install paper-digest
```

**或从源码安装：**

```bash
git clone https://github.com/alpha/paper-digest.git
cd paper-digest
pip install -e .
```

**需要 Python 3.10+**，仅依赖 `requests` + `rich`。

---

## ⚡ Quick Start — 30 seconds to first digest

```bash
pip install paper-digest
paper-digest digest --topic "RAG" --top 5
```

Rich-formatted results appear in your terminal immediately. Add `--output digest.md` to save as Markdown.

---

## 🔧 用法

### `digest` — 抓取最新论文并生成摘要

```bash
# 查看最新 RAG 论文 Top 10
paper-digest digest --topic "RAG" --top 10

# 自定义数量 + 导出 Markdown
paper-digest digest --topic "LLM" --top 5 --output llm-digest.md

# 跳过排序，按 arXiv 默认顺序输出
paper-digest digest --topic "transformer" --no-sort
```

### 输出示例（终端）

运行 `paper-digest digest --topic "RAG" --top 3`：

```
╭──────────────────────────────────────────────────────────────────────────────╮
│ 📄 paper-digest — RAG — 3 papers                                             │
╰──────────────────────────────────────────────────────────────────────────────╯

╭────┬─────────────────────────────────────────────────────────────────────────╮
│1.  │ Constrained Dominant Sets for Multimodal Document Question Answering    │
│    │   Ambuj Mehrish, Sebatiano Vascon                                       │
│    │   📅 2026-06-05  📎 2606.07252v1  🔥 -0.29                              │
│    │   🏷 cs.IR                                                               │
│    │                                                                         │
│    │   Long multimodal document question answering is limited by which       │
│    │ evidence reaches the reader, rather than by the quantity retrieved...   │
│    │                                                                         │
│2.  │ Didact: A Cross-Domain Capability Discovery System for Defence          │
│    │   Aarya Bodhankar, Aditya Joshi, Bao Gia Doan, et al.                   │
│    │   📅 2026-06-05  📎 2606.06942v1  🔥 -0.29                              │
│    │   🏷 cs.CL, cs.AI                                                        │
│    │                                                                         │
│3.  │ HKVM-RAG: Key-Value-Separated Hypergraph Evidence Organization for      │
│    │ Multi-Hop RAG                                                           │
│    │   Mingyu Zhang, Ying Ma                                                 │
│    │   📅 2026-06-05  📎 2606.07218v1  🔥 -0.86                              │
│    │   🏷 cs.IR, cs.CL                                                        │
│    │                                                                         │
│    │   Multi-hop RAG poses a data-engineering problem beyond passage         │
│    │ matching: under fixed retrieval budgets, a system must organize...      │
│    │                                                                         │
╰────┴─────────────────────────────────────────────────────────────────────────╯
```

每篇论文显示：
- **标题** + **作者**（3 人以上自动缩略为 `et al.`）
- 📅 发表日期  📎 arXiv ID  🔥 TF-IDF 相关性分数
- 🏷 分类标签
- 摘要前 250 字（带 `...` 截断提示）

### 导出 Markdown

```bash
paper-digest digest --topic "LLM" --top 5 --output llm-digest.md
```

生成结构化的 Markdown 文件，包含论文标题、作者、发表日期、相关性分数和摘要，可直接用于笔记、周报或分享。

### `subscribe` — 管理订阅（开发中）

```bash
paper-digest subscribe
```

### `read` — 查看单篇论文详情

```bash
paper-digest read 2401.12345
```

输出完整摘要 + 结构化分析面板（关键词、贡献类型、新颖度评分、方法论标签），适合快速深读一篇论文。

---

## 📁 项目结构

```
paper-digest/
├── paper_digest/
│   ├── __init__.py       # 包信息（v0.1.0）
│   ├── cli.py            # CLI 入口（argparse + 3 个子命令）
│   ├── arxiv_client.py   # arXiv API 客户端（retry + 1h 缓存）
│   ├── sorter.py         # 手写 TF-IDF 排序器（零外部依赖）
│   ├── summarizer.py     # 规则摘要生成器（关键词/贡献分类/新颖度/方法论）
│   └── formatter.py      # 终端（rich）+ Markdown 输出格式化
├── tests/
│   ├── test_arxiv_client.py
│   ├── test_sorter.py
│   ├── test_summarizer.py
│   ├── test_formatter.py
│   ├── test_cli.py
│   └── test_placeholder.py
├── pyproject.toml
└── README.md
```

---

## ⚖️ 与同类工具对比

| | paper-digest | arxiv-sanity | paper-qa | Semantic Scholar API |
|---|---|---|---|---|
| 安装难度 | `pip install` 即用 | 需部署 React 前端 | `pip install` + LLM key | HTTP API，无 CLI |
| LLM 依赖 | ❌ 纯规则，离线可用 | ❌ 无 LLM | ✅ 必须 | ❌ |
| 排序 | TF-IDF 相关性 | 嵌入相似度 | 无 | 引用量 / 日期 |
| 摘要 | 结构化（关键词/贡献/新颖度/方法论） | 无 | 问答式 | 无 |
| 输出 | 终端（rich 表格）+ Markdown | Web 界面 | 终端 | API 响应 |
| 推送 | 🚧 多渠道 | 内建 | 无 | 无 |
| API Key 需求 | ❌ 无 | ❌ 无 | ✅ OpenAI | ✅ |
| 离线可用（缓存后） | ✅ 是 | ❌ 需联网 | ❌ 需 LLM API | ❌ 仅在线 |
| 测试覆盖 | ✅ 71 测试，全绿 | ❌ 不明确 | ❌ 不明确 | N/A |

**paper-digest = 零配置 + 零成本 + 零 LLM 依赖**。开箱即用，适合：

- **研究者**：每天 30 秒扫完当天 arXiv 新论文，不错过重要进展
- **小团队 / 独立开发者**：无 API Key 预算，不依赖 OpenAI 或任何付费服务
- **内网 / 隔离环境**：缓存后完全离线可用，数据不出本地

---

## 🧪 开发

```bash
pip install -e ".[dev]"
pytest --cov=paper_digest
```

### 测试覆盖（71 tests, all green ✅）

| 模块 | 测试内容 | 数量 |
|------|---------|------|
| **arxiv_client** | API 调用 + 缓存 + 重试逻辑 + XML 解析 + `fetch_by_id` | 11 |
| **sorter** | TF-IDF 分词、排序准确性、边界情况 | 8 |
| **summarizer** | 关键词提取、贡献分类、新颖度估计、方法论检测 | 24 |
| **formatter** | 终端输出 + Markdown 导出 + 单篇详情面板 | 16 |
| **cli** | 命令解析、参数处理、`read` 路径 | 11 |
| **placeholder** | 包导入 | 1 |

---

## 📐 架构设计原则

1. **零外部 AI 依赖** — 摘要、排序全用规则实现，不依赖 LLM API，可离线运行
2. **幂等缓存** — arXiv 请求缓存 1 小时，重复调用不重复请求
3. **模块化** — 抓取、排序、摘要、格式化严格分离，可独立替换
4. **渐进增强** — 基础功能 CLI 优先，后续差异化特性逐步叠加

---

## 🗺️ Roadmap

- **v0.2** ✅: `read <arxiv_id>` 单篇详情（全文 + 结构化摘要）
- **v0.3**: 订阅管理（`subscribe` 命令）+ email 推送
- **v0.4**: LLM 增强摘要（检测本地 Ollama 或 API key 时触发）
- **v0.5**: 主题趋势分析 + 可视化 · 个性化推荐

---

## 📄 License

MIT

---

<div align="center">
<i>Built by Alpha Team (A-Tech) · Arena Cycle 20</i>
</div>
