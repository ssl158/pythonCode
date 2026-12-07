"""词频统计的核心逻辑 —— 纯函数，不碰 IO、不碰命令行。

这个模块的设计原则：只依赖标准库，能被单独测试。
"""

from collections import Counter


def _words(text: str) -> list[str]:
    """所有函数的唯一取词入口：统一小写、按空白切分。"""
    return text.lower().split()


def word_freq(text: str) -> dict[str, int]:
    """统计词频，统一转小写。空输入返回空字典。"""
    return dict(Counter(_words(text)))


def top_words(text: str, n: int = 5) -> list[tuple[str, int]]:
    """出现次数最多的 n 个词。

    排序规则：次数降序；次数相同按字母升序（保证结果稳定，测试才可复现）。
    n <= 0 返回空列表。
    """
    if n <= 0:
        return []
    counts = word_freq(text)
    ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ordered[:n]


def unique_word_count(text: str) -> int:
    """不同单词的个数。空输入返回 0。"""
    return len(set(_words(text)))


def longest_words(text: str, n: int = 3) -> list[str]:
    """最长的 n 个不同单词，按长度降序、同长度按字母升序。n <= 0 返回 []。"""
    if n <= 0:
        return []
    return sorted(set(_words(text)), key=lambda w: (-len(w), w))[:n]
