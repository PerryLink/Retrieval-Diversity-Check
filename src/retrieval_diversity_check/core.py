from typing import List, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def check_diversity(texts: List[str], threshold: float = 0.9) -> dict:
    """检查文本列表的多样性

    Args:
        texts: 文本列表
        threshold: 相似度阈值,默认0.9

    Returns:
        包含检测结果的字典
    """
    if len(texts) < 2:
        raise ValueError("至少需要 2 个文本进行比较")

    # 向量化
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(texts)

    # 计算相似度矩阵
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # 找出重复对
    duplicates = []
    duplicate_indices = set()

    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            sim = similarity_matrix[i][j]
            if sim > threshold:
                duplicates.append((i, j, sim))
                duplicate_indices.add(i)
                duplicate_indices.add(j)

    duplicate_count = len(duplicate_indices)
    token_savings = (duplicate_count / len(texts)) * 100 if len(texts) > 0 else 0

    return {
        'total_texts': len(texts),
        'duplicate_count': duplicate_count,
        'token_savings': token_savings,
        'duplicates': duplicates,
        'similarity_matrix': similarity_matrix
    }
