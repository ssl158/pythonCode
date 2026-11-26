"""
01_probe_classes.py —— 第七课：类与对象（行为探针）

Python 版本要求：3.14
依赖：无（只用标准库）

用法：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 07-classes/01_probe_classes.py

每一段都以 "A. / B. ..." 开头，对应讲义里的表格编号。
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import ClassVar

SEP: str = "=" * 18


# ---------------------------------------------------------------- A. __init__ / self
class User:
    """最普通的类：self 是显式的第一个参数。"""

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"我是 {self.name}，{self.age} 岁"


def probe_init() -> None:
    print(SEP, "A. __init__ 与 self", SEP)

    u = User("保尔", 30)
    print(f"u.greet()          = {u.greet()}")
    # 下面这行和上面完全等价 —— 方法只是「第一个参数是实例」的普通函数
    print(f"User.greet(u)      = {User.greet(u)}")

    print(f"u.__dict__         = {u.__dict__}")
    print("所以 self 不是 this：它就是一个普通参数，只是名字约定叫 self。")


# ---------------------------------------------------------------- B. 没有真正的私有
class Account:
    def __init__(self) -> None:
        self._balance = 100  # 单下划线：约定「别碰」，但没有强制
        self.__pin = "1234"  # 双下划线：会被改名（name mangling）


def probe_private() -> None:
    print(SEP, "B. 私有只是约定", SEP)

    a = Account()
    print(f"a._balance          = {a._balance}   <- 约定私有，但照读不误")

    # 双下划线会被改名为 _类名__属性名
    # 故意用 getattr：直接写 a._Account__pin 会让静态检查器认为该属性不存在
    print(f"a._Account__pin     = {getattr(a, '_Account__pin')}   <- 改名后的真名")  # noqa: B009

    try:
        getattr(a, "__pin")
    except AttributeError as err:
        print(f"a.__pin             -> AttributeError: {err}")

    print("name mangling 只是改名字，不是访问控制 —— 知道规则就能拿到。")


# ---------------------------------------------------------------- C. 类属性 vs 实例属性
class Tag:
    """items 是【类属性】：所有实例共用同一个 list。

    标成 ClassVar 只是向读代码的人和 ruff 表明「我明确知道这是类属性」，
    共享行为不会有任何改变 —— 这正是下面要演示的坑。
    """

    items: ClassVar[list[str]] = []

    def __init__(self, name: str) -> None:
        self.name = name  # 实例属性：每个实例自己的


class SafeTag:
    """safe_items 在 __init__ 里创建：每个实例各有一个。"""

    def __init__(self, name: str) -> None:
        self.name = name
        self.safe_items: list[str] = []


def probe_class_attr() -> None:
    print(SEP, "C. 类属性会被共享", SEP)

    t1, t2 = Tag("第一个"), Tag("第二个")
    t1.items.append("x")
    print(f"t1.items = {t1.items}")
    print(f"t2.items = {t2.items}        <- 被连带改了！")

    s1, s2 = SafeTag("第一个"), SafeTag("第二个")
    s1.safe_items.append("x")
    print(f"\ns1.safe_items = {s1.safe_items}")
    print(f"s2.safe_items = {s2.safe_items}        <- 互不影响")

    # 换个不可变值就露馅了：赋值会在实例上新建属性，类属性还在
    t1.name = "改了"
    print(f"\nt1.name = {t1.name}，t2.name = {t2.name}   <- 不可变=安全，可变=共享")


# ---------------------------------------------------------------- D. __eq__ 与 ==
class Plain:
    def __init__(self, x: int) -> None:
        self.x = x


@dataclass
class DataPoint:
    x: int
    y: int


def probe_eq() -> None:
    print(SEP, "D. == 默认比的是身份", SEP)

    p1, p2 = Plain(1), Plain(1)
    print(f"Plain(1) == Plain(1)      = {p1 == p2}      <- 普通类默认 False！")
    print(f"p1 is p2                  = {p1 is p2}")

    d1, d2 = DataPoint(1, 2), DataPoint(1, 2)
    print(f"DataPoint(1,2) == 同值     = {d1 == d2}       <- dataclass 自动生成 __eq__")
    print(f"d1 is d2                  = {d1 is d2}")
    print(f"repr(d1)                  = {d1!r}   <- __repr__ 也是自动生成的")


# ---------------------------------------------------------------- E. 抽象类
class Shape(ABC):
    """抽象基类：只定义接口，不允许直接实例化。"""

    @abstractmethod
    def area(self) -> float:
        """子类必须实现。"""

    def describe(self) -> str:
        return f"{type(self).__name__} 的面积是 {self.area():.2f}"


class Circle(Shape):
    def __init__(self, r: float) -> None:
        self.r = r

    def area(self) -> float:
        return 3.14159 * self.r**2


class BadShape(Shape):
    """故意不实现 area —— 实例化时会炸。"""


def probe_abstract() -> None:
    print(SEP, "E. 抽象类", SEP)

    c = Circle(2)
    print(f"Circle(2).area()     = {c.area():.2f}")
    print(f"Circle(2).describe() = {c.describe()}")

    try:
        Shape()  # type: ignore[abstract]
    except TypeError as err:
        print(f"Shape()              -> TypeError: {err}")

    try:
        BadShape()  # type: ignore[abstract]
    except TypeError as err:
        print(f"BadShape()           -> TypeError: {err}")


# ---------------------------------------------------------------- F. @property
class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price  # 走 setter，会校验

    @property
    def price(self) -> float:
        """读的时候调这个。"""
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """写的时候调这个。"""
        if value < 0:
            raise ValueError("价格不能为负")
        self._price = value

    @property
    def price_with_tax(self) -> float:
        """只读属性：没有 setter，赋值会报错。"""
        return round(self._price * 1.13, 2)


def probe_property() -> None:
    print(SEP, "F. @property", SEP)

    p = Product("键盘", 100)
    print(f"p.price            = {p.price}")
    print(f"p.price_with_tax   = {p.price_with_tax}   <- 算出来的，不是存的")

    p.price = 200
    print(f"改价后 p.price      = {p.price}")

    try:
        p.price = -1
    except ValueError as err:
        print(f"p.price = -1       -> ValueError: {err}")

    try:
        p.price_with_tax = 1  # type: ignore[misc]
    except AttributeError as err:
        print(f"p.price_with_tax=1 -> AttributeError: {err}")


# ---------------------------------------------------------------- 附加：MRO
class A:
    def hello(self) -> str:
        return "A"


class B(A):
    def hello(self) -> str:
        return "B"


class C(A):
    def hello(self) -> str:
        return "C"


class D(B, C):
    pass


def probe_mro() -> None:
    print(SEP, "附. 多继承与 MRO", SEP)

    print(f"D().hello() = {D().hello()}   <- 按 MRO 顺序找第一个")
    print("D.__mro__ =")
    for cls in D.__mro__:
        print(f"    {cls.__name__}")
    print("搜索顺序 = MRO 列表顺序，从左到右，第一个命中的赢。")


def main() -> None:
    probe_init()
    probe_private()
    probe_class_attr()
    probe_eq()
    probe_abstract()
    probe_property()
    probe_mro()


if __name__ == "__main__":
    main()
