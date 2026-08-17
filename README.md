<div align="center">

# Retrieval-Diversity-Check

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

| Option | Default | Description |
|--------|---------|-------------|
| `-i`, `--input` | stdin | Input file path |
| `-f`, `--format` | `text` | Input format (`text` / `json`) |
| `-t`, `--threshold` | `0.9` | Similarity threshold |
| `-v`, `--verbose` | off | Show the similarity matrix |

## Development

```bash
poetry run pytest -v
```

## License

[Apache License 2.0](LICENSE) © 2026 PerryLink
