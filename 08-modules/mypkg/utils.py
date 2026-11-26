"""utils —— 一个普通的工具模块（一个 .py 文件就是一个模块）。

Python 版本要求：3.14
依赖：无
"""


def format_price(amount: float) -> str:
    """把 12.5 变成 '¥12.50'。"""
    return f"¥{amount:.2f}"


def parse_price(text: str) -> float:
    """把 '¥12.50' 变回 12.5。"""
    return float(text.lstrip("¥"))


if __name__ == "__main__":
    print(f"[utils] 被直接运行，format_price(9.9) = {format_price(9.9)}")
