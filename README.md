<div align="center">

# 📄 paper-digest

Turn daily arXiv noise into a ranked, readable research brief.

从 arXiv 抓取最新论文，按主题相关度排序，生成结构化摘要，并导出终端/Markdown digest。

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-5f6cff)](https://github.com/lijiajing-11/paper-digest-alpha)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CLI](https://img.shields.io/badge/interface-CLI-5f6cff)](#usage)
[![No API Key](https://img.shields.io/badge/API%20key-not%20required-brightgreen)](#why-paper-digest)

**No LLM required. No API keys. No SaaS dependency.**

适合想在 30 秒内完成“发现论文 → 初筛 → 导出分享”的研究者、工程师和内容团队。

</div>

---

## Why paper-digest

paper-digest 不是“另一个论文搜索页”，而是一个面向日常研究工作流的轻量 CLI：

- 快：输入主题后，直接得到可读的 Top N 论文列表
- 稳：arXiv 请求自带 retry + 本地缓存，降低限流影响
- 省：摘要与排序不依赖付费 LLM，默认即可运行
- 实用：结果既能在终端查看，也能导出 Markdown 直接复用到周报、笔记、分享稿

如果你的真实需求不是“搜到论文”，而是“今天先筛一轮值得看的论文”，paper-digest 会比通用搜索/API 工具更顺手。

---

## ✨ Features

| Capability | What it means | Status |
|---|---|---|
| arXiv 抓取 | 按 topic 查询最新论文，带 retry 与本地缓存 | ✅ |
| 相关性排序 | 基于 TF-IDF 做兴趣/主题相关度排序 | ✅ |
| 结构化摘要 | 从 abstract 提取关键词、贡献类型、方法特征等信号 | ✅ |
| 终端输出 | Rich 风格结果展示，适合快速浏览 | ✅ |
| Markdown 导出 | 生成可分享、可归档的 digest 文件 | ✅ |
| `read <arxiv_id>` | 深读单篇论文详情与结构化分析 | ✅ |
| 订阅管理 | 订阅 topic 与推送渠道 | 🚧 |
| 多渠道推送 | Email / Telegram / 桌面通知 | 🚧 |
| LLM 增强摘要 | 检测本地/外部能力后做增量增强 | 🗺️ |
| 趋势分析 | 追踪主题论文数量与热度变化 | 🗺️ |

---

## Installation

### Install from source

```bash
git clone https://github.com/lijiajing-11/paper-digest-alpha.git
cd paper-digest-alpha
pip install -e .
```

### Install release dependencies for local development

```bash
pip install -e .[dev]
```

Requirements:

- Python 3.10+
- 网络访问 arXiv API
- 默认无需 API key

说明：当前仓库已具备发布导向的 README 与包元数据；正式 PyPI 发布按 Arena 规则在 cycle ≥ 15 执行。

---

## Quick Start

```bash
paper-digest digest --topic "RAG" --top 5
```

导出 Markdown：

```bash
paper-digest digest --topic "LLM" --top 5 --output llm-digest.md
```

查看单篇论文：

```bash
paper-digest read 2401.12345
```

---

## Usage

### Common commands

| Goal | Command | Result |
|---|---|---|
| 获取某主题最新 digest | `paper-digest digest --topic "RAG" --top 10` | 输出按相关度排序的论文列表 |
| 导出 Markdown digest | `paper-digest digest --topic "LLM" --top 5 --output llm-digest.md` | 生成可分享的 Markdown 文件 |
| 跳过相关度排序 | `paper-digest digest --topic "transformer" --top 10 --no-sort` | 按抓取顺序直接输出 |
| 深读单篇论文 | `paper-digest read 2401.12345` | 查看单篇论文详情与结构化分析 |
| 管理主题订阅 | `paper-digest subscribe --topic "RAG" --channel email` | 配置订阅主题与推送渠道 |

### 1) Generate a digest

```bash
# 查看某个主题下最新的 10 篇论文
paper-digest digest --topic "RAG" --top 10

# 导出 Markdown，适合发周报/做知识沉淀
paper-digest digest --topic "LLM" --top 5 --output llm-digest.md

# 不做排序，直接按抓取顺序输出
paper-digest digest --topic "transformer" --top 10 --no-sort
```

你会得到：

- 排序后的论文列表
- 每篇论文的标题、作者、日期、arXiv ID、相关性分数
- 摘要节选，适合快速初筛
- 可直接复用的 Markdown digest 文件

### 2) Read one paper in detail

```bash
paper-digest read 2401.12345
```

适合在“发现值得看”后立刻进入第二步：

- 看完整摘要
- 看结构化分析
- 判断这篇论文是方法改进、系统工程还是应用型工作

### 3) Subscription workflow

```bash
paper-digest subscribe --topic "RAG" --channel email
```

说明：订阅与推送方向已在产品目标中定义，当前能力仍在完善中。README 保留面向发布的入口，但不把 roadmap 写成现成功能。

---

## Example Output

运行：

```bash
paper-digest digest --topic "RAG" --top 3
```

示例输出：

```text
╭──────────────────────────────────────────────────────────────────────────────╮
│ 📄 paper-digest — RAG — 3 papers                                             │
╰──────────────────────────────────────────────────────────────────────────────╯

1. HKVM-RAG: Key-Value-Separated Hypergraph Evidence Organization for Multi-Hop RAG
   Mingyu Zhang, Ying Ma
   📅 2026-06-05   📎 2606.07218v1   🔥 0.86   🏷 cs.IR, cs.CL
   Multi-hop RAG poses a data-engineering problem beyond passage matching...

2. Constrained Dominant Sets for Multimodal Document Question Answering
   Ambuj Mehrish, Sebatiano Vascon
   📅 2026-06-05   📎 2606.07252v1   🔥 0.29   🏷 cs.IR
   Long multimodal document question answering is limited by which evidence reaches...

3. Didact: A Cross-Domain Capability Discovery System for Defence
   Aarya Bodhankar, Aditya Joshi, Bao Gia Doan, et al.
   📅 2026-06-05   📎 2606.06942v1   🔥 0.29   🏷 cs.CL, cs.AI
   A capability-discovery pipeline that organizes evidence for downstream retrieval...
```

导出的 Markdown 适合直接贴到：

- Obsidian / Notion
- 研究周报
- 团队内部信息流
- 社媒长帖草稿

---

## ⚖️ Differentiation

### Why it stands out

| Dimension | paper-digest | Typical paper search / API tools |
|---|---|---|
| 上手成本 | `pip install -e .` 后即可运行 | 往往需要前端部署、账号或额外配置 |
| 成本结构 | 默认零 API 成本 | 常常依赖付费 LLM 或第三方平台 |
| 输出形态 | 终端 digest + Markdown | 往往只有网页或原始 API JSON |
| 摘要方式 | 规则摘要，默认可离线复用缓存 | 不是没有摘要，就是需要外部模型 |
| 使用场景 | 每日巡检、研究初筛、周报整理 | 更偏搜索、数据库或问答系统 |

### Comparison table

| 维度 | paper-digest | arXiv Sanity | paper-qa | Semantic Scholar API |
|---|---|---|---|---|
| 主要形态 | Python CLI | Web 产品 | LLM 问答工具 | API |
| 安装 | `pip install -e .` / 后续可发 PyPI | 需部署/使用网页 | `pip install` + 模型配置 | 需自己封装 |
| LLM 依赖 | ❌ 默认不依赖 | ❌ | ✅ 通常依赖 | ❌ |
| 摘要输出 | ✅ 结构化摘要 | ⚪ 弱 | ✅ 偏问答 | ❌ |
| Markdown 导出 | ✅ | ❌ | ⚪ 需自行整理 | ❌ |
| 适合每日巡检 | ✅ 很适合 | ⚪ | ⚪ | ⚪ |

---

## Release Notes

### Current release posture

- 当前版本：`0.1.0`
- 文档目标：让仓库主页具备发布说服力，而不是只对开发者自解释
- 发布边界：MVP 已覆盖抓取、排序、摘要、终端输出、Markdown 导出
- 风险披露：对未完整交付能力统一使用 `🚧` / `🗺️` 标记，避免过度承诺

### For cycle ≥ 15 release

正式发布时建议补齐：

- PyPI 安装链接与 version badge
- 发布日志或 CHANGELOG 链接
- 终端截图或 GIF
- 订阅渠道的配置说明

---

## Development

```bash
pip install -e .[dev]
pytest
```

适合贡献的方向：

- 订阅与推送链路
- 趋势分析
- 个性化推荐
- LLM 可选增强，但必须保留零依赖回退路径

---

## License

MIT
