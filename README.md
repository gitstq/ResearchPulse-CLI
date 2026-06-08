# 🔍 ResearchPulse-CLI

<p align="center">
  <strong>Lightweight Terminal AI Multi-Source Information Aggregation & Deep Research Engine</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Dependencies-Zero-success.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-informational.svg" alt="Cross Platform">
</p>

<p align="center">
  <a href="#-简体中文">简体中文</a> ·
  <a href="#-繁體中文">繁體中文</a> ·
  <a href="#-english">English</a>
</p>

---

## 🇨🇳 简体中文

### 🎉 项目介绍

**ResearchPulse-CLI** 是一款轻量级终端AI多源信息聚合与深度研究引擎。它能够从多个信息源（Web搜索、GitHub、Hacker News、RSS）自动聚合信息，结合智能分析引擎进行关键词提取、主题聚类、情感分析和深度研究，最终生成结构化的Markdown研究报告。

**灵感来源**：受GitHub Trending上热门AI Agent信息聚合工具启发，独立自研开发，实现零外部依赖、纯Python标准库驱动的轻量级方案。

**差异化亮点**：
- 🚀 **零外部依赖** — 纯Python 3.8+标准库，无需安装任何第三方包
- 📡 **多源聚合** — 支持Web搜索、GitHub、Hacker News、RSS四大信息源
- 🧠 **智能分析** — 关键词提取、主题检测、情感分析、自动摘要
- 📝 **报告生成** — 一键生成结构化Markdown研究报告
- 🎨 **彩色终端** — 美观的终端UI，支持自动检测终端色彩能力
- 📜 **历史记录** — 自动保存搜索历史，支持配置管理

### ✨ 核心特性

- 🔍 **多源搜索** — 一条命令同时搜索Web、GitHub、Hacker News、RSS
- 🔥 **趋势追踪** — 实时获取GitHub Trending和Hacker News热门话题
- 🧠 **智能摘要** — 三级分析深度（快速/标准/深度），自动提取关键信息
- 📊 **情感分析** — 基于词典的情感倾向分析，支持中英文
- 🏷️ **主题聚类** — 自动识别AI、开发、安全、云等8大主题领域
- 📝 **报告导出** — 生成包含摘要、关键发现、主题分析、情感概览的完整报告
- ⚙️ **配置管理** — 灵活的配置系统，支持自定义参数
- 📜 **搜索历史** — 自动记录操作历史，方便回溯

### 🚀 快速开始

**环境要求**：
- Python 3.8 或更高版本
- 无需安装任何第三方依赖

**安装与运行**：

```bash
# 克隆仓库
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI

# 直接运行（无需安装）
python researchpulse.py search "AI development tools"

# 查看帮助
python researchpulse.py --help
```

**核心命令**：

```bash
# 🔍 多源搜索
python researchpulse.py search "machine learning" --sources web,github,hn --limit 10

# 🔥 查看趋势
python researchpulse.py trending --category all --limit 10

# 🧠 生成智能摘要
python researchpulse.py digest "GPT-5" --depth deep

# 📝 生成研究报告
python researchpulse.py report "AI agents" --output report.md --sources web,github

# ⚙️ 管理配置
python researchpulse.py config --set default_limit=20
python researchpulse.py config --list

# 📜 查看历史
python researchpulse.py history --limit 20
```

### 📖 详细使用指南

#### 搜索功能

`search` 命令支持从多个信息源同时搜索，自动计算相关性评分并排序：

```bash
# 基础搜索
python researchpulse.py search "Python web framework"

# 指定信息源和数量
python researchpulse.py search "kubernetes" --sources web,github --limit 15

# 可用信息源: web, github, rss, hn
```

#### 智能摘要

`digest` 命令对搜索结果进行深度分析，提取关键信息：

```bash
# 快速扫描（3个要点）
python researchpulse.py digest "Rust programming" --depth quick

# 标准分析（7个要点）
python researchpulse.py digest "Rust programming" --depth standard

# 深度研究（15个要点）
python researchpulse.py digest "Rust programming" --depth deep
```

#### 研究报告

`report` 命令生成完整的Markdown研究报告，包含：
- 📋 执行摘要
- 🔑 关键发现
- 🏷️ 主题分析
- 📊 情感概览
- 🔎 关键词分析
- 📡 来源分解

### 💡 设计思路与迭代规划

**设计理念**：以"零依赖"为核心原则，用纯Python标准库实现完整的多源信息聚合与智能分析能力，让任何Python环境都能即开即用。

**技术选型**：
- 纯Python标准库（urllib、json、re、collections等）
- DuckDuckGo Lite作为Web搜索后端（无需API Key）
- GitHub API + Hacker News API（公开免费）
- 基于TF-IDF的简化关键词提取算法
- 基于词典的情感分析方法

**后续规划**：
- [ ] 添加更多信息源（ArXiv、ProductHunt等）
- [ ] 支持导出PDF/HTML格式报告
- [ ] 添加交互式TUI界面
- [ ] 支持代理配置（适配中国大陆网络环境）
- [ ] 添加定时监控和告警功能

### 📦 打包与部署

本项目为纯Python脚本工具，无需打包。直接克隆即可使用：

```bash
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI
python researchpulse.py --help
```

**运行测试**：
```bash
python tests/test_all.py
```

### 🤝 贡献指南

欢迎贡献代码！请遵循以下规范：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feat/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feat/amazing-feature`)
5. 发起 Pull Request

提交信息请遵循 Angular 规范：`feat:` / `fix:` / `docs:` / `refactor:` / `test:` / `chore:`

### 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。

---

## 🇹🇼 繁體中文

### 🎉 專案介紹

**ResearchPulse-CLI** 是一款輕量級終端AI多源資訊聚合與深度研究引擎。它能夠從多個資訊源（Web搜尋、GitHub、Hacker News、RSS）自動聚合資訊，結合智慧分析引擎進行關鍵詞提取、主題聚類、情感分析和深度研究，最終生成結構化的Markdown研究報告。

**靈感來源**：受GitHub Trending上熱門AI Agent資訊聚合工具啟發，獨立自研開發，實現零外部依賴、純Python標準庫驅動的輕量級方案。

**差異化亮點**：
- 🚀 **零外部依賴** — 純Python 3.8+標準庫，無需安裝任何第三方套件
- 📡 **多源聚合** — 支援Web搜尋、GitHub、Hacker News、RSS四大資訊源
- 🧠 **智慧分析** — 關鍵詞提取、主題偵測、情感分析、自動摘要
- 📝 **報告生成** — 一鍵生成結構化Markdown研究報告
- 🎨 **彩色終端** — 美觀的終端UI，支援自動偵測終端色彩能力
- 📜 **歷史記錄** — 自動儲存搜尋歷史，支援設定管理

### ✨ 核心特性

- 🔍 **多源搜尋** — 一條命令同時搜尋Web、GitHub、Hacker News、RSS
- 🔥 **趨勢追蹤** — 即時取得GitHub Trending和Hacker News熱門話題
- 🧠 **智慧摘要** — 三級分析深度（快速/標準/深度），自動提取關鍵資訊
- 📊 **情感分析** — 基於詞典的情感傾向分析，支援中英文
- 🏷️ **主題聚類** — 自動識別AI、開發、安全、雲等8大主題領域
- 📝 **報告匯出** — 生成包含摘要、關鍵發現、主題分析、情感概覽的完整報告
- ⚙️ **設定管理** — 靈活的設定系統，支援自訂參數
- 📜 **搜尋歷史** — 自動記錄操作歷史，方便回溯

### 🚀 快速開始

**環境需求**：
- Python 3.8 或更高版本
- 無需安裝任何第三方依賴

**安裝與執行**：

```bash
# 克隆倉庫
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI

# 直接執行（無需安裝）
python researchpulse.py search "AI development tools"

# 查看幫助
python researchpulse.py --help
```

**核心命令**：

```bash
# 🔍 多源搜尋
python researchpulse.py search "machine learning" --sources web,github,hn --limit 10

# 🔥 查看趨勢
python researchpulse.py trending --category all --limit 10

# 🧠 生成智慧摘要
python researchpulse.py digest "GPT-5" --depth deep

# 📝 生成研究報告
python researchpulse.py report "AI agents" --output report.md --sources web,github

# ⚙️ 管理設定
python researchpulse.py config --set default_limit=20
python researchpulse.py config --list

# 📜 查看歷史
python researchpulse.py history --limit 20
```

### 📖 詳細使用指南

#### 搜尋功能

`search` 命令支援從多個資訊源同時搜尋，自動計算相關性評分並排序：

```bash
# 基礎搜尋
python researchpulse.py search "Python web framework"

# 指定資訊源和數量
python researchpulse.py search "kubernetes" --sources web,github --limit 15

# 可用資訊源: web, github, rss, hn
```

#### 智慧摘要

`digest` 命令對搜尋結果進行深度分析，提取關鍵資訊：

```bash
# 快速掃描（3個要點）
python researchpulse.py digest "Rust programming" --depth quick

# 標準分析（7個要點）
python researchpulse.py digest "Rust programming" --depth standard

# 深度研究（15個要點）
python researchpulse.py digest "Rust programming" --depth deep
```

#### 研究報告

`report` 命令生成完整的Markdown研究報告，包含：
- 📋 執行摘要
- 🔑 關鍵發現
- 🏷️ 主題分析
- 📊 情感概覽
- 🔎 關鍵詞分析
- 📡 來源分解

### 💡 設計思路與迭代規劃

**設計理念**：以「零依賴」為核心原則，用純Python標準庫實現完整的多源資訊聚合與智慧分析能力，讓任何Python環境都能即開即用。

**技術選型**：
- 純Python標準庫（urllib、json、re、collections等）
- DuckDuckGo Lite作為Web搜尋後端（無需API Key）
- GitHub API + Hacker News API（公開免費）
- 基於TF-IDF的簡化關鍵詞提取演算法
- 基於詞典的情感分析方法

**後續規劃**：
- [ ] 新增更多資訊源（ArXiv、ProductHunt等）
- [ ] 支援匯出PDF/HTML格式報告
- [ ] 新增互動式TUI介面
- [ ] 支援代理設定（適配中國大陸網路環境）
- [ ] 新增定時監控和告警功能

### 📦 打包與部署

本專案為純Python腳本工具，無需打包。直接克隆即可使用：

```bash
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI
python researchpulse.py --help
```

**執行測試**：
```bash
python tests/test_all.py
```

### 🤝 貢獻指南

歡迎貢獻程式碼！請遵循以下規範：

1. Fork 本倉庫
2. 建立功能分支 (`git checkout -b feat/amazing-feature`)
3. 提交變更 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feat/amazing-feature`)
5. 發起 Pull Request

提交資訊請遵循 Angular 規範：`feat:` / `fix:` / `docs:` / `refactor:` / `test:` / `chore:`

### 📄 開源協議

本專案基於 [MIT License](LICENSE) 開源。

---

## 🇺🇸 English

### 🎉 About

**ResearchPulse-CLI** is a lightweight terminal-based AI multi-source information aggregation and deep research engine. It automatically collects information from multiple sources (Web search, GitHub, Hacker News, RSS), applies intelligent analysis for keyword extraction, topic clustering, sentiment analysis, and generates structured Markdown research reports.

**Inspiration**: Inspired by trending AI Agent information aggregation tools on GitHub Trending, independently developed with zero external dependencies, powered entirely by the Python standard library.

**Differentiation Highlights**:
- 🚀 **Zero Dependencies** — Pure Python 3.8+ standard library, no third-party packages needed
- 📡 **Multi-Source Aggregation** — Web search, GitHub, Hacker News, RSS support
- 🧠 **Intelligent Analysis** — Keyword extraction, topic detection, sentiment analysis, auto-summarization
- 📝 **Report Generation** — One-click structured Markdown research report generation
- 🎨 **Colorful Terminal** — Beautiful terminal UI with auto color capability detection
- 📜 **Search History** — Automatic history tracking with configuration management

### ✨ Core Features

- 🔍 **Multi-Source Search** — Search across Web, GitHub, Hacker News, RSS simultaneously
- 🔥 **Trend Tracking** — Real-time GitHub Trending and Hacker News hot topics
- 🧠 **Smart Digest** — Three analysis depths (quick/standard/deep) with automatic key point extraction
- 📊 **Sentiment Analysis** — Dictionary-based sentiment analysis supporting English and Chinese
- 🏷️ **Topic Clustering** — Auto-detection across 8 major domains (AI, Dev, Security, Cloud, etc.)
- 📝 **Report Export** — Full reports with summary, key findings, thematic analysis, sentiment overview
- ⚙️ **Configuration** — Flexible config system with customizable parameters
- 📜 **History** — Automatic operation logging for easy recall

### 🚀 Quick Start

**Requirements**:
- Python 3.8 or higher
- No third-party dependencies required

**Installation & Running**:

```bash
# Clone the repository
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI

# Run directly (no installation needed)
python researchpulse.py search "AI development tools"

# View help
python researchpulse.py --help
```

**Core Commands**:

```bash
# 🔍 Multi-source search
python researchpulse.py search "machine learning" --sources web,github,hn --limit 10

# 🔥 View trending
python researchpulse.py trending --category all --limit 10

# 🧠 Generate smart digest
python researchpulse.py digest "GPT-5" --depth deep

# 📝 Generate research report
python researchpulse.py report "AI agents" --output report.md --sources web,github

# ⚙️ Manage configuration
python researchpulse.py config --set default_limit=20
python researchpulse.py config --list

# 📜 View history
python researchpulse.py history --limit 20
```

### 📖 Detailed Usage Guide

#### Search

The `search` command queries multiple sources simultaneously with automatic relevance scoring:

```bash
# Basic search
python researchpulse.py search "Python web framework"

# Specify sources and result count
python researchpulse.py search "kubernetes" --sources web,github --limit 15

# Available sources: web, github, rss, hn
```

#### Smart Digest

The `digest` command performs deep analysis on search results:

```bash
# Quick scan (3 key points)
python researchpulse.py digest "Rust programming" --depth quick

# Standard analysis (7 key points)
python researchpulse.py digest "Rust programming" --depth standard

# Deep research (15 key points)
python researchpulse.py digest "Rust programming" --depth deep
```

#### Research Report

The `report` command generates a comprehensive Markdown research report including:
- 📋 Executive Summary
- 🔑 Key Findings
- 🏷️ Thematic Analysis
- 📊 Sentiment Overview
- 🔎 Keyword Analysis
- 📡 Source Breakdown

### 💡 Design Philosophy & Roadmap

**Design Philosophy**: "Zero dependencies" as the core principle — using only the Python standard library to deliver complete multi-source information aggregation and intelligent analysis, making it instantly usable in any Python environment.

**Technical Choices**:
- Pure Python standard library (urllib, json, re, collections, etc.)
- DuckDuckGo Lite for web search backend (no API key needed)
- GitHub API + Hacker News API (public & free)
- Simplified TF-IDF keyword extraction algorithm
- Dictionary-based sentiment analysis approach

**Roadmap**:
- [ ] Add more sources (ArXiv, ProductHunt, etc.)
- [ ] PDF/HTML report export support
- [ ] Interactive TUI interface
- [ ] Proxy configuration support
- [ ] Scheduled monitoring & alerting

### 📦 Installation & Deployment

This is a pure Python script tool — no packaging needed. Just clone and run:

```bash
git clone https://github.com/gitstq/ResearchPulse-CLI.git
cd ResearchPulse-CLI
python researchpulse.py --help
```

**Run Tests**:
```bash
python tests/test_all.py
```

### 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork this repository
2. Create a feature branch (`git checkout -b feat/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feat/amazing-feature`)
5. Open a Pull Request

Please follow Angular commit convention: `feat:` / `fix:` / `docs:` / `refactor:` / `test:` / `chore:`

### 📄 License

This project is licensed under the [MIT License](LICENSE).
