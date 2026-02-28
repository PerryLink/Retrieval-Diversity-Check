# Retrieval Diversity Check

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/pypi-v0.1.0-orange.svg)](https://pypi.org/project/retrieval-diversity-check/)

A tool to detect diversity in retrieval results using cosine similarity to identify duplicate content and optimize token usage in RAG systems.

检测检索结果的多样性,使用余弦相似度识别重复内容,帮助优化 RAG 系统的 Token 使用。

---

## English

### Features

- 🔍 Calculate similarity between retrieval results using cosine similarity
- ⚠️ Identify duplicate content when similarity > 0.9
- 💰 Provide intuitive token savings statistics
- 🎨 Beautiful command-line output powered by rich library
- 📊 Support for text and JSON input formats
- 🔧 Customizable similarity threshold

### Quick Start

**Installation**

```bash
pip install retrieval-diversity-check
```

Or using Poetry:

```bash
poetry add retrieval-diversity-check
```

**Basic Usage**

Read from file (one text per line):

```bash
retrieval-diversity-check -i input.txt
```

Read from stdin:

```bash
echo -e "text1\ntext2\ntext1" | retrieval-diversity-check
```

**JSON Format Input**

```bash
retrieval-diversity-check -i data.json -f json
```

JSON format example:
```json
["text1", "text2", "text3"]
```

**Adjust Similarity Threshold**

```bash
retrieval-diversity-check -i input.txt -t 0.85
```

**Show Detailed Similarity Matrix**

```bash
retrieval-diversity-check -i input.txt -v
```

### CLI Parameters

- `-i, --input PATH` - Input file path (default: stdin)
- `-f, --format [text|json]` - Input format (default: text)
- `-t, --threshold FLOAT` - Similarity threshold (default: 0.9)
- `-v, --verbose` - Show detailed similarity matrix
- `-o, --output PATH` - Save results to file (optional)
- `--help` - Show help information

### Output Examples

**Duplicates Detected**

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  Retrieval Diversity Check Results         ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Total texts: 10
Unique texts: 6
Duplicate texts: 4

⚠️  Detected 4 duplicate sources
💰 Saved 40% tokens for you

Duplicate text pairs:
  • Text #1 ↔ Text #3 (similarity: 0.95)
  • Text #2 ↔ Text #5 (similarity: 0.92)
```

**No Duplicates**

```
✅ No duplicate content detected
Information entropy: High
All 10 texts have sufficient diversity
```

### Project Structure

```
retrieval-diversity-check/
├── src/
│   └── retrieval_diversity_check/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py          # Command-line interface
│       ├── core.py         # Core diversity checking logic
│       └── utils.py        # Utility functions
├── tests/
│   └── test_core.py
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
```

### Tech Stack

- **Python**: 3.8+
- **scikit-learn**: Cosine similarity calculation
- **rich**: Beautiful terminal output
- **numpy**: Numerical computations

### Development

Install dependencies:

```bash
poetry install
```

Run tests:

```bash
poetry run pytest tests/
```

### License

Apache License 2.0 - see [LICENSE](LICENSE) file for details.

Copyright 2026 Chance Dean <novelnexusai@outlook.com>

---

## 中文

### 核心特性

- 🔍 使用余弦相似度计算检索结果之间的相似度
- ⚠️ 当相似度 > 0.9 时识别为重复内容并发出警告
- 💰 提供直观的 Token 节省统计
- 🎨 美观的命令行输出(基于 rich 库)
- 📊 支持文本和 JSON 格式输入
- 🔧 可自定义相似度阈值

### 快速开始

**安装**

```bash
pip install retrieval-diversity-check
```

或使用 Poetry:

```bash
poetry add retrieval-diversity-check
```

**基本用法**

从文件读取(每行一个文本):

```bash
retrieval-diversity-check -i input.txt
```

从标准输入读取:

```bash
echo -e "文本1\n文本2\n文本1" | retrieval-diversity-check
```

**JSON 格式输入**

```bash
retrieval-diversity-check -i data.json -f json
```

JSON 格式示例:
```json
["文本1", "文本2", "文本3"]
```

**调整相似度阈值**

```bash
retrieval-diversity-check -i input.txt -t 0.85
```

**显示详细相似度矩阵**

```bash
retrieval-diversity-check -i input.txt -v
```

### CLI 参数

- `-i, --input PATH` - 输入文件路径(默认: stdin)
- `-f, --format [text|json]` - 输入格式(默认: text)
- `-t, --threshold FLOAT` - 相似度阈值(默认: 0.9)
- `-v, --verbose` - 显示详细相似度矩阵
- `-o, --output PATH` - 保存结果到文件(可选)
- `--help` - 显示帮助信息

### 输出示例

**检测到重复**

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃  检索多样性检查结果                        ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

总文本数: 10
唯一文本: 6
重复文本: 4

⚠️  检测到 4 个重复源
💰 已为您节省 40% Token

重复文本对:
  • 文本 #1 ↔ 文本 #3 (相似度: 0.95)
  • 文本 #2 ↔ 文本 #5 (相似度: 0.92)
```

**无重复内容**

```
✅ 未检测到重复内容
信息熵: 高
所有 10 个文本都具有足够的多样性
```

### 项目结构

```
retrieval-diversity-check/
├── src/
│   └── retrieval_diversity_check/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py          # 命令行接口
│       ├── core.py         # 核心多样性检查逻辑
│       └── utils.py        # 工具函数
├── tests/
│   └── test_core.py
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
```

### 技术栈

- **Python**: 3.8+
- **scikit-learn**: 余弦相似度计算
- **rich**: 美观的终端输出
- **numpy**: 数值计算

### 开发

安装依赖:

```bash
poetry install
```

运行测试:

```bash
poetry run pytest tests/
```

### 许可证

Apache License 2.0 - 详见 [LICENSE](LICENSE) 文件。

版权所有 2026 Chance Dean <novelnexusai@outlook.com>
