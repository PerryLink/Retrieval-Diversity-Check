import pytest
from retrieval_diversity_check.core import check_diversity


def test_normal_case_with_duplicates():
    texts = [
        "这是第一个文本",
        "这是第二个文本",
        "这是第一个文本",  # 与第一个重复
        "完全不同的内容"
    ]
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 4
    assert result['duplicate_count'] >= 2
    assert len(result['duplicates']) > 0


def test_no_duplicates():
    texts = [
        "Python 编程语言",
        "机器学习算法",
        "数据库设计",
        "网络安全"
    ]
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 4
    assert result['duplicate_count'] == 0
    assert len(result['duplicates']) == 0


def test_all_identical():
    texts = ["相同的文本"] * 5
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 5
    assert result['duplicate_count'] == 5
    assert result['token_savings'] == 100.0


def test_minimum_texts():
    texts = ["文本一", "文本二"]
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 2


def test_insufficient_texts():
    with pytest.raises(ValueError):
        check_diversity(["单个文本"])


def test_threshold_adjustment():
    texts = [
        "Python 是一门编程语言",
        "Python 是一种编程语言"
    ]
    result_high = check_diversity(texts, threshold=0.95)
    result_low = check_diversity(texts, threshold=0.5)
    assert result_low['duplicate_count'] >= result_high['duplicate_count']
