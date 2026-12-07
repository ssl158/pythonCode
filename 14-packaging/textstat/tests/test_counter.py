"""counter 的测试 —— 注意它 import 的是装好的包，不是相对路径。"""

import pytest

from textstat import longest_words, top_words, unique_word_count, word_freq


def test_word_freq_basic() -> None:
    assert word_freq("To be or not to be") == {"to": 2, "be": 2, "or": 1, "not": 1}


def test_word_freq_empty() -> None:
    assert word_freq("") == {}


def test_word_freq_ignores_case() -> None:
    assert word_freq("Vue vue VUE") == {"vue": 3}


@pytest.mark.parametrize(
    ("text", "n", "expected"),
    [
        ("a b b c c c", 2, [("c", 3), ("b", 2)]),
        ("a b b c c c", 0, []),
        ("a b b c c c", -1, []),
        ("", 3, []),
    ],
)
def test_top_words(text: str, n: int, expected: list[tuple[str, int]]) -> None:
    assert top_words(text, n) == expected


def test_top_words_tie_breaks_by_alphabet() -> None:
    """同分时按字母序 —— 没有这条，结果顺序不确定，测试会随机挂。"""
    assert top_words("b a d c", 4) == [("a", 1), ("b", 1), ("c", 1), ("d", 1)]


@pytest.mark.parametrize(
    ("text", "expected"),
    [("a b  c d", 4), ("a b a d", 3), ("Vue vue VUE", 1), ("", 0)],
)
def test_unique_word_count(text: str, expected: int) -> None:
    assert unique_word_count(text) == expected


@pytest.mark.parametrize(
    ("text", "n", "expected"),
    [
        ("alpha beta gammas", 2, ["gammas", "alpha"]),
        ("", 3, []),
        ("alpha beta gamma", 0, []),
        ("alpha beta gamma", -1, []),
    ],
)
def test_longest_words(text: str, n: int, expected: list[str]) -> None:
    assert longest_words(text, n) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("apple zebra mango", ["apple", "mango", "zebra"]),  # 全 5 字母
        ("alphaa gammas betaaa", ["alphaa", "betaaa", "gammas"]),  # 全 6 字母
        ("zeta beta mike", ["beta", "mike", "zeta"]),  # 全 4 字母
    ],
)
def test_longest_words_same_length_ties(text: str, expected: list[str]) -> None:
    assert longest_words(text, 3) == expected
