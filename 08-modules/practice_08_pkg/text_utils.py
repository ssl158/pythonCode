from collections import Counter


def word_freq(text: str) -> dict[str, int]:
    """统计词频，统一小写，返回普通 dict（不是 Counter）。"""
    return dict(Counter(text.lower().split()))
