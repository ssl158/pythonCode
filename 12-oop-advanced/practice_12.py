"""practice_12.py —— 第十二课练习
Python 版本要求：3.14
依赖：无（只用标准库）
"""

from typing import Protocol, overload, runtime_checkable


class Temperature:
    """摄氏温度值对象。

    要求实现：
    - __init__(self, celsius: float)
    - __str__  -> "25.0°C"
    - __repr__ -> "Temperature(celsius=25.0)"
    - __eq__   -> 用容差 1e-9 比较（浮点不能用 ==）
    - __lt__   -> 让 sorted() 能直接排序
    - __add__  -> 温度 + 温度，返回新 Temperature
    - __hash__ -> 一定要自己写（原因见提示 1）
    """

    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    def __str__(self) -> str:
        return f"{self.celsius:.1f}°C"

    def __repr__(self) -> str:
        return f"Temperature(celsius={self.celsius:.1f})"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Temperature):
            return NotImplemented
        return self.celsius == value.celsius

    def is_close(self, other: Temperature) -> bool:
        """需要容差的地方显式调这个，别藏在 == 里。"""
        return abs(self.celsius - other.celsius) < 1e-9

    def __lt__(self, value: object) -> bool:
        if not isinstance(value, Temperature):
            return NotImplemented
        return self.celsius < value.celsius

    def __add__(self, value: object) -> Temperature:
        if not isinstance(value, Temperature):
            return NotImplemented
        return Temperature(self.celsius + value.celsius)

    def __hash__(self) -> int:
        return hash(self.celsius)


class Ring:
    """定长环形缓冲区，满了覆盖最旧的。

    - __init__(self, capacity: int)：capacity <= 0 抛 ValueError
    - push(self, item: str) -> None
    - __len__      -> 当前元素个数
    - __getitem__  -> 支持 0 基索引和负索引，越界自然抛 IndexError
    - __contains__ -> 成员判断
    要求：只用这四个魔术方法 + push，别另外加 to_list() 之类的方法。
    """

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity 应大于 0")
        self._capacity = capacity
        self._container: list[str] = []

    def push(self, item: str) -> None:
        self._container.append(item)
        self._container = self._container[-self._capacity :]

    def __len__(self) -> int:
        return len(self._container)

    @overload
    def __getitem__(self, index: int) -> str: ...
    @overload
    def __getitem__(self, index: slice) -> list[str]: ...
    def __getitem__(self, index: int | slice) -> list[str] | str:
        return self._container[index]

    def __contains__(self, value: str) -> bool:
        return value in self._container


@runtime_checkable
class Serializable(Protocol):
    """只要能 to_dict 就算。"""

    def to_dict(self) -> dict[str, object]: ...


class User:
    """有 to_dict，返回 {"id": ..., "name": ...}"""

    def __init__(self, id: int, name: str) -> None:
        self.id = id
        self.name = name

    def to_dict(self) -> dict[str, object]:
        return {"id": self.id, "name": self.name}


class Order:
    """有 to_dict，返回 {"oid": ..., "total": ...}"""

    def __init__(self, oid: str, total: str) -> None:
        self.oid = oid
        self.total = total

    def to_dict(self) -> dict[str, object]:
        return {"oid": self.oid, "total": self.total}


class Logger:
    """方法叫 dump 不叫 to_dict —— 故意不符合协议。"""

    def dump(self) -> str:
        return "叫 dump 不叫 to_dict"


def dump_all(items: list[Serializable]) -> list[dict[str, object]]:
    """按顺序收集每个元素的 to_dict()。空列表返回 []。"""
    return [item.to_dict() for item in items]


# ---------- 预测题：先写答案，再运行验证 ----------
# 下面是四条链，请在注释里写下你的预测，然后跑一遍对答案。


class Base:
    def label(self) -> str:
        return "Base"


class WithId(Base):
    def label(self) -> str:
        return "Id(" + super().label() + ")"


class WithTime(Base):
    def label(self) -> str:
        return "Time(" + super().label() + ")"


class Full(WithId, WithTime):
    pass


# 预测 Full().label() = ? Id...
# 预测 Full.__mro__ 顺序 = ? Full -> ID  -> Time -> Base -> object


def main() -> None:
    print(str(Temperature(25)))
    print(repr(Temperature(25)))
    print(Temperature(25.0) == Temperature(25.0 + 1e-12))
    print(sorted([Temperature(30), Temperature(10), Temperature(20)]))
    print(Temperature(20) + Temperature(5))
    print(hash(Temperature(25)) == hash(Temperature(25)))
    print(Temperature(25) in {Temperature(25)})
    r1 = Ring(3)
    r1.push("a")
    r1.push("b")
    r1.push("c")
    r1.push("d")
    r1.push("e")
    print(len(r1))
    print(r1[0])
    print(r1[-1])
    print("a" in r1)
    print("e" in r1)
    print(dump_all([User(1, "张三"), Order("a", "12")]))
    print(isinstance(Logger(), Serializable))
    print(Full().label())
    print(Full.__mro__)


if __name__ == "__main__":
    main()
