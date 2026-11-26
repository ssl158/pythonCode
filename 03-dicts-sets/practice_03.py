"""
practice_03.py —— 第三课练习
Python 版本要求:3.14
依赖
"""


def word_count(text: str) -> dict[str, int]:
    """统计每个单词出现次数。统一转小写，忽略空串。"""
    words: list[str] = text.lower().split()
    count: dict[str, int] = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """按首字母分组，键统一小写。每组内保持原列表顺序。"""
    result: dict[str, list[str]] = {}
    for word in words:
        initial = word[:1].lower()
        result.setdefault(initial, []).append(word)
    return result


def common_keys(a: dict[str, int], b: dict[str, int]) -> set[str]:
    """返回两个字典共同拥有的键。"""
    a_key = a.keys()
    b_key = b.keys()
    return a_key & b_key


def main() -> None:
    print(word_count("To be or not to be"))
    print(word_count(""))
    print(group_by_first_letter(["apple", "Avocado", "banana"]))
    print(group_by_first_letter([]))
    print(common_keys({"a": 1, "b": 2}, {"b": 3, "c": 4}))
    print(common_keys({"a": 1}, {"b": 2}))


if __name__ == "__main__":
    main()
