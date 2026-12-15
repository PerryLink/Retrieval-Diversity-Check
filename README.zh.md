<div align="center">

# Retrieval-Diversity-Check

**使用 TF-IDF 余弦相似度检测检索结果中的重复内容、帮助减少 RAG 系统冗余 Token 的命令行工具。**

*已移植到 [dsh-library](https://github.com/PerryLink/dsh-library) —— PerryLink DSH 插件家族的一员。*

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · [简体中文](README.zh.md)

</div>

---

## 功能简介

Retrieval-Diversity-Check 读取一组检索文本，使用 TF-IDF 与余弦相似度计算两两之间的相似度，并把超过可配置阈值的文本合并为重复簇。它输出每个簇保留一条文本后的保留数、可删除的冗余文本数，以及预计可节省的 Token 占比。

## 功能特性

- 基于 TF-IDF 向量化计算余弦相似度（scikit-learn）
- 英文按单词切分，中文按可配置的字符 n-gram（默认 2–4）切分，无空格中文也能比较
- 超过可配置阈值（默认 `0.9`）即判定为重复并合并成簇
- 输出重复文本对与去重后的 Token 节省估算
- 支持文本（每行一条）与 JSON 列表两种输入格式
- 可选相似度矩阵视图（`-v`）
- 可选 JSON 结果文件输出（`-o`）
- 使用 Rich 渲染终端输出

## 快速开始

需要 Python 3.8+ 与 [Poetry](https://python-poetry.org/)。

```bash
git clone https://github.com/PerryLink/Retrieval-Diversity-Check.git
cd Retrieval-Diversity-Check
poetry install
```

## 使用方法

```bash
# 从文件读取（每行一条文本）
retrieval-diversity-check -i input.txt

# 从标准输入读取
echo -e "text1\ntext2\ntext1" | retrieval-diversity-check

# JSON 列表输入
retrieval-diversity-check -i data.json -f json

# 调整阈值并显示相似度矩阵
retrieval-diversity-check -i input.txt -t 0.85 -v

# 将结果保存为 JSON
retrieval-diversity-check -i input.txt -o result.json

# 配置中文 char n-gram 范围
retrieval-diversity-check -i input.txt --cjk-ngram-min 2 --cjk-ngram-max 4
```

JSON 输入是一个纯字符串列表：

```json
["text1", "text2", "text3"]
```

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `-i`, `--input` | stdin | 输入文件路径 |
| `-f`, `--format` | `text` | 输入格式（`text` / `json`） |
| `-t`, `--threshold` | `0.9` | 相似度阈值 |
| `-v`, `--verbose` | 关 | 显示相似度矩阵 |
| `-o`, `--output` | — | 将结果保存为 JSON 文件 |
| `--cjk-ngram-min` | `2` | 中文 char n-gram 最小长度 |
| `--cjk-ngram-max` | `4` | 中文 char n-gram 最大长度 |

检测到重复时，工具会输出重复文本对及其相似度分数，以及可节省的 Token 百分比：

```
总文本数: 10
去重后保留文本: 6
可删除重复文本: 4
Token 估算: 总计 120，去重后 72

⚠️  检测到 4 条可删除的冗余文本
💰 预计可节省 40% Token（基于估算）

重复文本对:
  • 文本 #1 ↔ 文本 #3 (相似度: 0.95)
  • 文本 #2 ↔ 文本 #5 (相似度: 0.92)
```

未检测到重复时，它会报告所有文本两两相似度均未超过阈值。工具不计算信息熵。

## 指标口径

- `unique_count`：重复簇的数量（相似度严格大于阈值的文本对通过并查集合并后的连通分量数），也就是去重后保留的文本数；每个簇保留第一条文本。
- `duplicate_count`：`total_texts - unique_count`，即可删除的冗余文本数，不是重复文本对的数量。
- `duplicates`：所有相似度超过阈值的文本对。三个及以上文本组成的簇会产生多于冗余文本数的文本对。
- `token_savings`：按每个簇保留第一条文本估算的 Token 节省占比，公式为 `(total_token_estimate - kept_token_estimate) / total_token_estimate * 100`。Token 估算规则为每个 CJK 字符计 1、每个连续 ASCII 字母/数字词计 1，是近似值，不是具体模型的 tokenizer 计数。
- 相似度基于 TF-IDF 向量计算：英文按单词、中文按字符 n-gram（默认 2–4，可配置）。
- 默认阈值 `0.9` 较严格。近似中文句子可能只得到中等相似度；如需标记近义改写，可降低 `--threshold`。

基于 scikit-learn、NumPy 与 Rich 构建；测试使用 pytest。

## 开发

```bash
poetry run pytest -v
```

## 相关项目

- [dsh-library](https://github.com/PerryLink/dsh-library) —— 本工具已移植进的 DSH 插件
- [PerryLink](https://github.com/PerryLink) —— PerryLink DSH 插件家族

## 许可证

[Apache License 2.0](LICENSE) © 2026 PerryLink
