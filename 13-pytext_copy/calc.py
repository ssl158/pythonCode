"""第十三课的被测模块：一个小计算器 + 购物车。

这个文件叫 calc.py 而不是 test_calc.py —— 被测代码和测试代码分开放，
是 pytest 的基本约定。

Python 版本要求：3.14
依赖：无（只用标准库）
"""

from dataclasses import dataclass


def add(a: float, b: float) -> float:
    """两数相加"""
    return a + b


def divide(a: float, b: float) -> float:
    """a 除以 b. b 为 0 时让 ZoreDivisionsError 自然抛出, 不自己拦截."""
    return a / b


def average(nums: list[float]) -> float:
    """平均值. 空列表 抛出 ValueError."""
    if not nums:
        raise ValueError("空列表没有平均值")
    return sum(nums) / len(nums)


@dataclass
class Item:
    name: str
    price: float
    qty: int = 1

    def subtotal(self) -> float:
        return self.price * self.qty


class Cart:
    """购物车,用来演示 [每个测试都要拿到一个干净的实例]"""

    def __init__(self) -> None:
        self.items: list[Item] = []

    def add(self, name: str, price: float, qty: int = 1) -> None:
        if price < 0:
            raise ValueError("价格不能为负")
        if qty <= 0:
            raise ValueError("数量必须大于 0")
        self.items.append(Item(name, price, qty))

    def total(self) -> float:
        return sum(item.subtotal() for item in self.items)

    def __len__(self) -> int:
        return len(self.items)
