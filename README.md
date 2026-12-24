<!-- perrylink-dsh-ported-banner -->
> **Status: Reference Archive — Active development moved to `PerryLink/dsh-library`.**
> 核心能力已迁入 `dsh-library` 持续演进，本仓作为独立 Python 参考实现归档保存。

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

Retrieval-Diversity-Check reads a list of retrieved texts and measures their pairwise similarity using TF-IDF and cosine similarity. Pairs above a configurable threshold are grouped into duplicate clusters. It reports how many texts remain after deduplication, how many redundant texts can be dropped, and an estimate of the token savings from dropping them.

## Features

- Cosine similarity via TF-IDF vectorization (scikit-learn)
- English word tokens plus configurable Chinese character n-grams (default 2–4) for text without spaces
- Duplicate clustering above a configurable threshold (default `0.9`)
- Duplicate pair list and token-savings estimate for the deduplicated set
- Text (one per line) and JSON list input formats
- Optional similarity-matrix view (`-v`)
- Optional machine-readable JSON result file (`-o`)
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

# Save the result as JSON
retrieval-diversity-check -i input.txt -o result.json

# Configure Chinese character n-grams
retrieval-diversity-check -i input.txt --cjk-ngram-min 2 --cjk-ngram-max 4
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
| `-o`, `--output` | — | Save the result as a JSON file |
| `--cjk-ngram-min` | `2` | Minimum length of Chinese character n-grams |
| `--cjk-ngram-max` | `4` | Maximum length of Chinese character n-grams |

When duplicates are found, the tool prints the duplicate pairs with their similarity scores and the estimated token savings:

```
总文本数: 10
去重后保留文本: 6
可删除重复文本: 4
Token 估算: 总计 120，去重后 72

⚠️  检测到 4 条可删除的冗余文本
💰 预计可节省 40% Token（基于估算）

重复文本对:
  • Text #1 ↔ Text #3 (similarity: 0.95)
  • Text #2 ↔ Text #5 (similarity: 0.92)
```

With no duplicates, it reports that all pairwise similarities are at or below the threshold. The tool does not compute an information-entropy score.

## Metric semantics

- `unique_count`: number of duplicate clusters, i.e. connected components of pairs whose similarity is strictly greater than the threshold. This is the number of texts kept after deduplication; the first text of each cluster is kept.
- `duplicate_count`: `total_texts - unique_count`, the number of redundant texts that can be dropped. It is not the number of duplicate pairs.
- `duplicates`: every pair whose similarity exceeds the threshold. A cluster of three or more similar texts contributes more pairs than the number of redundant texts.
- `token_savings`: estimated percentage of tokens removed when keeping the first text of each cluster, computed as `(total_token_estimate - kept_token_estimate) / total_token_estimate * 100`. Tokens are estimated as one per CJK character plus one per contiguous ASCII letter/digit word; this is an approximation, not a count from a model tokenizer.
- Similarity is computed on TF-IDF vectors: English words plus Chinese character n-grams (default 2–4, configurable).
- The default `0.9` threshold is strict. Near-duplicate Chinese sentences can yield moderate similarity scores, so lower `--threshold` when you want to flag paraphrases.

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
