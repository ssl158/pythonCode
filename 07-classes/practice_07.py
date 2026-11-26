"""practice_07.py —— 第七课练习
Python 版本要求：3.14
依赖：无
"""

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


class InsufficientFundsError(Exception):
    """余额不足时抛出"""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        """balance 存在 _balance里, 对外只暴露只读 property"""
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        """只读: 外部能读,不能直接赋值."""
        return self._balance

    def deposit(self, amount: float) -> None:
        """存入 amount <= 0 抛出 valueError"""
        if amount <= 0:
            raise ValueError("金额不能小于等于0!!!")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        """取出: amount <= 0 抛出 ValueError;
        余额不足时抛出InsufficientFundsErrors"""
        if amount <= 0:
            raise ValueError("金额不能小于等于0!!!")
        if self._balance < amount:
            raise InsufficientFundsError("余额不足")
        self._balance -= amount


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describe(self) -> str:
        return f"{type(self).__name__} 的面积是 {self.area():.2f}"


class Circle(Shape):
    def __init__(self, r: float) -> None:
        self.r = r

    def area(self) -> float:
        return math.pi * (self.r**2)


class Rectangle(Shape):
    def __init__(self, w: float, h: float) -> None:
        self.w = w
        self.h = h

    def area(self) -> float:
        return self.w * self.h


def total_area(shapes: list[Shape]) -> float:
    """所有图形面积之和，空列表返回 0.0。"""
    return sum((shape.area() for shape in shapes), 0.0)


@dataclass
class Student:
    name: str
    scores: list[float] = field(default_factory=list)

    def average(self) -> float:
        """平均分,scores为空时返回0.0"""
        return sum(self.scores) / len(self.scores) if self.scores else 0.0


def main() -> None:
    b = BankAccount("张三")
    print(b.balance)
    b.deposit(100)
    print(b.balance)
    b.withdraw(30)
    print(b.balance)
    try:
        b.withdraw(100)
    except InsufficientFundsError as err:
        print(f"InsufficientFundsError:{err}")
    try:
        b.deposit(-1)
    except ValueError as err:
        print(f"ValueError:{err}")
    try:
        b.balance = 999
    except AttributeError as err:
        print(f"AttributeError:{err}")

    print(f"{Circle(1).area():.5f}")
    print(f"{Rectangle(2, 3).area()}")
    print(total_area([Circle(1), Rectangle(2, 3)]))
    print(total_area([]))
    try:
        Shape()
    except TypeError as err:
        print(f"TypeError:{err}")

    print(Student("a", [90, 80]) == Student("a", [90, 80]))
    print(Student("a", [90, 80]) == Student("a", [80, 90]))
    print(Student("b").scores)


if __name__ == "__main__":
    main()
