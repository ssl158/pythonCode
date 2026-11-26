"""
practice_02.py —— 第二课练习
Python 版本要求:3.14
依赖
"""


def top_n(scores: list[float], n: int) -> list[float]:
    """返回分数最高的 n 个，降序排列。不修改传入的 scores。
    n <= 0 抛 ValueError；n 大于长度时返回全部。"""
    if n <= 0:
        raise ValueError("n 应为正整数")
    # ranked : list[float] = sorted(scores)[::-1]
    ranked: list[float] = sorted(scores, reverse=True)
    print(f"原本scores: {scores}")
    return ranked[:n]


def reverse_text(text: str) -> str:
    """用切片反转字符串。"""
    return text[::-1]


def split_head(items: list[str]) -> tuple[str, list[str]]:
    """拆成 (第一个, 剩下的列表)。空列表抛 ValueError。"""
    if not items:
        raise ValueError("列表为空")
    first, *rest = items
    return (first, rest)


def main() -> None:
    print(top_n([88.5, 92, 76, 95, 60], 3))
    print(top_n([88.5, 92, 76, 95, 60], 10))
    try:
        print(top_n([2, 51, 5, 3, 34], 0))
    except ValueError as err:
        print(f"n 小于等于零时：{err}")
    print(reverse_text("上海自来水来自海上"))
    print(reverse_text("上海自来水来自海"))
    print(split_head(["html", "css"]))
    try:
        print(split_head([]))
    except ValueError as err:
        print(f"列表为空时:{err}")


if __name__ == "__main__":
    main()
