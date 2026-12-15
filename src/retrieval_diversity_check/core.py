"""检索结果多样性检查核心逻辑。"""

import re
from typing import List, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

_CJK_RANGES = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
_CJK_RUN_RE = re.compile(f"[{_CJK_RANGES}]+")
_CJK_CHAR_RE = re.compile(f"[{_CJK_RANGES}]")
_WORD_RE = re.compile(r"(?u)\b\w\w+\b")
_ASCII_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def _make_analyzer(cjk_ngram_range: Tuple[int, int]):
    """构造同时支持英文单词和中文 char n-gram 的 TF-IDF analyzer。"""
    low, high = cjk_ngram_range

    def analyze(text: str) -> List[str]:
        text = text.lower()
        tokens = []

        # 中文没有空格分隔，按字符 n-gram 切分；短于 min 的中文串保留原文。
        for run in _CJK_RUN_RE.findall(text):
            produced = False
            for n in range(low, high + 1):
                if n > len(run):
                    break
                for start in range(len(run) - n + 1):
                    tokens.append(run[start:start + n])
                    produced = True
            if not produced:
                tokens.append(run)

        # 英文等其他语言沿用 TF-IDF 默认的 2 字符以上单词切分。
        non_cjk = _CJK_RUN_RE.sub(" ", text)
        tokens.extend(_WORD_RE.findall(non_cjk))
        return tokens

    return analyze


def estimate_tokens(text: str) -> int:
    """粗略估算文本 token 数。

    规则：每个 CJK 字符算 1 个 token，每个连续的 ASCII 字母/数字词算 1 个
    token。这是无需额外依赖的近似值，不能替代具体模型的 tokenizer。
    """
    return len(_CJK_CHAR_RE.findall(text)) + len(_ASCII_TOKEN_RE.findall(text))


def _find(parent: List[int], item: int) -> int:
    while parent[item] != item:
        parent[item] = parent[parent[item]]
        item = parent[item]
    return item


def _union(parent: List[int], left: int, right: int) -> None:
    root_left = _find(parent, left)
    root_right = _find(parent, right)
    if root_left != root_right:
        parent[root_right] = root_left


def _validate_ngram_range(cjk_ngram_range) -> Tuple[int, int]:
    if (
        not isinstance(cjk_ngram_range, tuple)
        or len(cjk_ngram_range) != 2
        or not all(isinstance(n, int) for n in cjk_ngram_range)
        or cjk_ngram_range[0] < 1
        or cjk_ngram_range[0] > cjk_ngram_range[1]
    ):
        raise ValueError("cjk_ngram_range 必须是 (min, max) 且满足 1 <= min <= max")
    return cjk_ngram_range


def check_diversity(
    texts: List[str],
    threshold: float = 0.9,
    cjk_ngram_range: Tuple[int, int] = (2, 4),
) -> dict:
    """检查文本列表的多样性。

    语义：
    - 相似度超过 threshold 的文本通过并查集聚成同一簇；
    - unique_count = 簇数，即去重后保留的文本数；
    - duplicate_count = 总文本数 - 簇数，即可以删除的冗余文本数；
    - token_savings = 按簇保留第一条文本时，估算可节省的 token 占比。

    Args:
        texts: 文本列表
        threshold: 相似度阈值,默认 0.9（严格大于阈值才算重复）
        cjk_ngram_range: 中文 char n-gram 的 (min, max)，默认 (2, 4)

    Returns:
        包含检测结果的字典
    """
    if len(texts) < 2:
        raise ValueError("至少需要 2 个文本进行比较")

    cjk_ngram_range = _validate_ngram_range(cjk_ngram_range)

    # 向量化：英文按单词、中文按可配置的字符 n-gram
    vectorizer = TfidfVectorizer(analyzer=_make_analyzer(cjk_ngram_range))
    tfidf_matrix = vectorizer.fit_transform(texts)

    # 计算相似度矩阵
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # 找出重复对，并用并查集合并成重复簇
    duplicates = []
    parent = list(range(len(texts)))

    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            sim = similarity_matrix[i][j]
            if sim > threshold:
                duplicates.append((i, j, sim))
                _union(parent, i, j)

    representatives = []
    seen_roots = set()
    for i in range(len(texts)):
        root = _find(parent, i)
        if root not in seen_roots:
            seen_roots.add(root)
            representatives.append(i)

    unique_count = len(representatives)
    duplicate_count = len(texts) - unique_count
    representative_set = set(representatives)
    duplicate_indices = [
        i for i in range(len(texts)) if i not in representative_set
    ]

    total_tokens = sum(estimate_tokens(text) for text in texts)
    kept_tokens = sum(estimate_tokens(texts[i]) for i in representatives)
    token_savings = (
        (total_tokens - kept_tokens) / total_tokens * 100 if total_tokens else 0.0
    )

    return {
        'total_texts': len(texts),
        'unique_count': unique_count,
        'duplicate_count': duplicate_count,
        'duplicate_indices': duplicate_indices,
        'total_token_estimate': total_tokens,
        'kept_token_estimate': kept_tokens,
        'token_savings': token_savings,
        'duplicates': duplicates,
        'similarity_matrix': similarity_matrix,
        'threshold': threshold,
        'cjk_ngram_range': cjk_ngram_range,
    }
