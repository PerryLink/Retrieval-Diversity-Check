<div align="center">

# Retrieval-Diversity-Check
[![Gitee](https://img.shields.io/badge/Gitee-mirror-c71d23?logo=gitee)](https://gitee.com/perrylink/retrieval-diversity-check)

**A CLI tool that detects duplicate content among retrieval results using TF-IDF cosine similarity to help reduce redundant tokens in RAG systems.**

*Ported into [dsh-library](https://github.com/PerryLink/dsh-library) — part of the PerryLink DSH Plugin Family.*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## What it does

Retrieval-Diversity-Check reads a list of retrieved texts and measures their pairwise similarity using TF-IDF and cosine similarity. Pairs above a configurable threshold are reported as duplicates, along with an estimate of the token share that could be saved by deduplication.

## Features

- Cosine similarity via TF-IDF vectorization (scikit-learn)
- Duplicate detection above a configurable threshold (default `0.9`)
- Token-savings estimate for the deduplicated set
- Text (one per line) and JSON list input formats
- Optional similarity-matrix view (`-v`)
- Rich-formatted terminal output

## Quick start

Requires Python 3.8+ and [Poetry](https://python-poetry.org/).

```bash
git clone https://github.com/PerryLink/Retrieval-Diversity-Check.git
cd Retrieval-Diversity-Check
poetry install
```

## Usage

```bash
# One text per line from a file
retrieval-diversity-check -i input.txt

# Read from stdin
echo -e "text1\ntext2\ntext1" | retrieval-diversity-check

# JSON list input
retrieval-diversity-check -i data.json -f json

# Adjust the threshold and show the similarity matrix
retrieval-diversity-check -i input.txt -t 0.85 -v
```

A JSON input is a plain list of strings:

```json
["text1", "text2", "text3"]
```

| Option | Default | Description |
|--------|---------|-------------|
| `-i`, `--input` | stdin | Input file path |
| `-f`, `--format` | `text` | Input format (`text` / `json`) |
| `-t`, `--threshold` | `0.9` | Similarity threshold |
| `-v`, `--verbose` | off | Show the similarity matrix |

When duplicates are found, the tool prints the duplicate pairs with their similarity scores and the saved-token percentage:

```
Total texts: 10
Unique texts: 6
Duplicate texts: 4

⚠️  Detected 4 duplicate sources
💰 Saved 40% tokens for you

Duplicate text pairs:
  • Text #1 ↔ Text #3 (similarity: 0.95)
  • Text #2 ↔ Text #5 (similarity: 0.92)
```

With no duplicates, it reports that all texts have sufficient diversity and high information entropy.

Built with scikit-learn, NumPy, and Rich; tests use pytest.

## Development

```bash
poetry run pytest -v
```

## Related

- [dsh-library](https://github.com/PerryLink/dsh-library) — the DSH plugin this tool was ported into
- [PerryLink](https://github.com/PerryLink) — the PerryLink DSH Plugin Family

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
