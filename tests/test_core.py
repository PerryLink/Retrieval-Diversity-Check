import pytest
from retrieval_diversity_check.core import check_diversity, estimate_tokens


def test_normal_case_with_duplicates():
    texts = [
        "这是第一个文本",
        "这是第二个文本",
        "这是第一个文本",  # 与第一个重复
        "完全不同的内容"
    ]
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 4
    assert result['unique_count'] == 3
    assert result['duplicate_count'] == 1
    assert len(result['duplicates']) == 1
    assert result['duplicates'][0][:2] == (0, 2)


def test_no_duplicates():
    texts = [
        "Python 编程语言",
        "机器学习算法",
        "数据库设计",
        "网络安全"
    ]
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 4
    assert result['unique_count'] == 4
    assert result['duplicate_count'] == 0
    assert result['token_savings'] == 0.0
    assert len(result['duplicates']) == 0


def test_all_identical_keeps_one_representative():
    texts = ["相同的文本"] * 5
    result = check_diversity(texts, threshold=0.9)
    assert result['total_texts'] == 5
    assert result['unique_count'] == 1
    assert result['duplicate_count'] == 4
    # 每条文本 5 个中文字符；保留 1 条，估算节省 4/5 = 80%
    assert result['total_token_estimate'] == 25
    assert result['kept_token_estimate'] == 5
    assert result['token_savings'] == pytest.approx(80.0)


def test_duplicate_count_is_redundant_texts_not_pairs():
    texts = ["alpha", "alpha", "beta", "beta"]
    result = check_diversity(texts, threshold=0.9)
    assert result['unique_count'] == 2
    assert result['duplicate_count'] == 2
    assert result['duplicate_indices'] == [1, 3]
    assert result['token_savings'] == pytest.approx(50.0)
    assert len(result['duplicates']) == 2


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


def test_chinese_without_spaces_has_nonzero_similarity():
    texts = ["今天天气很好", "今天天气非常好"]
    result = check_diversity(texts, threshold=0.2)
    assert result['similarity_matrix'][0][1] > 0.2
    assert result['duplicate_count'] == 1


def test_cjk_ngram_range_is_configurable():
    texts = ["今天天气很好", "今天天气非常好"]
    default = check_diversity(texts, threshold=0.5, cjk_ngram_range=(2, 4))
    unigrams = check_diversity(texts, threshold=0.5, cjk_ngram_range=(1, 1))

    assert default['cjk_ngram_range'] == (2, 4)
    assert unigrams['cjk_ngram_range'] == (1, 1)
    assert default['similarity_matrix'][0][1] < unigrams['similarity_matrix'][0][1]
    assert default['duplicate_count'] == 0
    assert unigrams['duplicate_count'] == 1


def test_invalid_cjk_ngram_range():
    with pytest.raises(ValueError):
        check_diversity(["文本一", "文本二"], cjk_ngram_range=(0, 2))
    with pytest.raises(ValueError):
        check_diversity(["文本一", "文本二"], cjk_ngram_range=(4, 2))


def test_estimate_tokens():
    assert estimate_tokens("hello world") == 2
    assert estimate_tokens("今天天气很好") == 6
    assert estimate_tokens("Python 是一门语言") == 1 + 5
