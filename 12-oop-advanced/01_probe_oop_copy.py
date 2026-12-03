"""第十二课: 面向对象进阶 ---- 魔术方法, MRO, __slots__ 与 Protocal.

Python 版本要求：3.14
依赖：无（只用标准库）
"""

from mimetypes import init
import sys
from dataclasses import dataclass
from typing import Protocol, runtime_checkable


SEP: str = "=" * 16

# ------------ A. __str__ 与 __repr__ 是两个人 ------------


class Point:
    """同一个对象, 两种显示方式"""

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        """给人看,随便怎么写,只要看得懂."""
        return f"点{self.x},{self.y}"

    def __repr__(self) -> str:
        """给开发者看,惯例是写成 [能重建这个对象的代码]"""
        return f"Point(x={self.x},y={self.y})"


def probe_str_repr() -> None:
    p = Point(3, 4)
    print(f"  str(p)   -> {p!s}")
    print(f"  repr(p)  -> {p!r}")
    print("  print(p) -> ", end="")
    print(p)

    print("\n  f-string 的默认与 !r:")
    print(f'    f"p"    -> {p}')
    print(f'    f"p!r"  -> {p!r}')

    print("\n  关键: 容器的 repr 用元素的 repr, 不是 str")
    print("    [p]      ->", [p])
    print("    {'k':p}  ->", {"k": p})
    print("     (所以打印 list 里的对象时, 你看到的是 __repr__ 的版本)")

    print("\n  没定义 __str__ 时会退回到__repr__:")

    class OnlyRepr:
        def __repr__(self) -> str:
            return "OnlyRepr()"

    print(f"    str(OnlyRepr())  -> {OnlyRepr()!s}")
    print(f"    print 出来       -> {OnlyRepr()}")


# ---------- B. 运算符重载 ----------


@dataclass(frozen=True)
class Money:
    """金额按 [分] 存整数,避免浮点误差,frozen = True 顺手给了 __hash__"""

    amount: int
    currency: str = "CNY"

    def __add__(self, other: Money) -> Money:
        if other.currency != self.currency:
            raise ValueError(f"币种不同: {self.currency} vs {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, times: int) -> Money:
        return Money(self.amount * times, self.currency)

    def __str__(self) -> str:
        return f"{self.amount / 100:.2f} {self.currency}"


def probe_operators() -> None:
    a = Money(1999)
    b = Money(1)
    print(f"  a = {a}   (amount=1999,单位是分)")
    print(f"  b = {b}   (amount=1,单位是分)")
    print(f"\n  a + b       = {a + b}   <-__add__")
    print(f"  a * 3       = {a * 3}   <- __mul__")
    print(f"  a == Money(1999) = {a == Money(1999)} <- dataclass 生成的 __eq__")
    print(f"  a == 1999    = {a == 1999}   <- 类型不同就 False,不抛错")
    print(f"  hash(a)      = {hash(a)}   <- frozen=True 才可哈希")
    print(f"  a + a        = {a + a}")

    print("\n  币种不同会抛:")
    try:
        _ = a + Money(1, "USD")
    except ValueError as err:
        print(f"    ValueError: {err}")

    print("\n  没实现 __radd__, 所以 1 + a 不行 (左侧是 int, 它不会算):")
    print("    真实代码里如果要支持,得再写一个 __radd__")


# ---------- C. 容器协议：几个魔术方法换来一堆能力 ----------


class Playlist:
    """只实现 __len__ / __getitem__ / __contains__"""

    def __init__(self, songs: list[str]) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index: int) -> str:
        print(f"      [调用 __getitem__({index!r})]")
        return self._songs[index]

    def __contains__(self, item: object) -> bool:
        return item in self._songs


def probe_container_protocol() -> None:
    pl = Playlist(["起风了", "晴天", "稻香"])

    print(f"  len(pl)      {len(pl)}   <- __len__")
    print("  pl[0]:")
    print(f"    结果 = {pl[0]}")

    print(" in 判断:")
    print(f"    '晴天' in pl = {'晴天' in pl}   <- __contains__")

    print("\n for 循环 (没有 __iter__,靠 [旧式迭代协议]):")
    for song in pl:
        print(f"    拿到 -> {song}")

    print("\n  上面每行都多打印了一次 [调用 __getitem__],")
    print("  因为 for 是从下标 0 开始一个个取, 取到 IndexError 为止.")
    print("  这就是 [没写 __iter__ 也能 for 的原因]")

    print("\n  切片时 __getitem__ 收到的是 slice 对象, 不是 int:")
    sliced = pl[1:3]  # pyright: ignore[reportArgumentType]
    print(f"    pl[1:3] = {sliced}   类型 = {type(sliced).__name__}")
    print("    标注写的是 -> str, 实际给了 list ---- 运行时没人检查这件事")


# ---------- D. super() 走的是 MRO，不是「父类」 ----------


class A:
    def hello(self) -> str:
        return "A"


class B(A):
    def hello(self) -> str:
        return "B->" + super().hello()


class C(A):
    def hello(self) -> str:
        return "C->" + super().hello()


class D(B, C):
    pass


class E(B, C):
    def hello(self) -> str:
        return "E->" + super().hello()


def probe_mro() -> None:
    print("  继承结构: A是基类,B(A) C(A), D(B, C), E(B, C)")
    print("\n  D.__mro__:")
    for klass in D.__mro__:
        print(f"    {klass.__name__}")
    print(f"\n  D().hello() = {D().hello()}")
    print(f"  E().hello() = {E().hello()}")
    print("\n  B里的 super().hello() 在 D 上居然走到了 C ----")
    print("  因为 super() 找的是 [MRO 里 B 的下一个],不是 [B 的父类 A]")
    print("  E 先写了 E-> 再找 super(),所以链条完整: E -> B -> C -> A")


# ---------- E. __slots__ 省内存 ----------


class WithDict:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


class WithSlots:
    __slots__ = ("x", "y")

    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


def measure(obj: object) -> int:
    """对象的真实开销 = 本体 + __dict__ (getsizeof 不会递归算挂在上面的东西)"""
    total: int = sys.getsizeof(obj)
    instance_dict = getattr(obj, "__dict__", None)
    if instance_dict is not None:
        total += sys.getsizeof(instance_dict)
    return total


def probe_slots() -> None:
    d = WithDict(1, 2)
    s = WithSlots(1, 2)

    print(
        f"  WithDict 的本体 {sys.getsizeof(d):> 3} B + __dict__"
        f"{sys.getsizeof(d.__dict__):>3} B = {measure(d)} B"
    )
    print(
        f"  WithSlots 的本体 {sys.getsizeof(s):>3} B + 没有 __dict__= {measure(s):>4} B"
    )

    print(
        "\n  注意: 单看 getsizeof 两者都是 48 字节 ---- 因为 __dict__ s是 [另一个对象]"
    )
    print("  getsizeof 不会递归去算它,这是个很容易踩的测量坑")

    count = 10_000
    total_dict = measure(d) * count
    total_slots = measure(s) * count
    print(f"\n  一万个实例: {total_dict:,} B  vs  {total_slots:,} B")
    print(
        f"  省下 {(total_dict - total_slots) / 1024:.0f} KB,约{total_dict / total_slots:.1f} 倍"
    )

    d.z = 3  # pyright: ignore[reportAttributeAccessIssue]  普通类运行时可以动态加属性
    print("\n  普通类可以随时加属性:")
    print(f"    d.z = 3 之后 d.__dict__ = {d.__dict__}")

    print("\n  有 __slots__ 的类加新属性会直接报错:")
    try:
        s.z = 3  # pyright: ignore[reportAttributeAccessIssue]
    except AttributeError as err:
        print(f"    AttributeError: {err}")

    print("\n  省下来的是 __dict__（一个哈希表）。实例一多，差距就明显了。")
    print("  代价：① 不能动态加属性 ② 和「非空 __slots__ 的父类」多继承会冲突")
    print("  （父类 slots 全为空时可以多继承；这才是准确的规则）")


# ---------- F. Protocol：结构化类型 ----------


@runtime_checkable
class Drawable(Protocol):
    """只要 [有 draw 方法] 就算, 不用显示继承"""

    def draw(self) -> str: ...


class Circle:
    def draw(self) -> str:
        return "画一个圈"


class Square:
    def draw(self) -> str:
        return "画一个方"


class Painter:
    def draw_a_lot(self) -> str:
        return "我不叫 draw"


def render(shape: Drawable) -> str:
    """参数是 Protocol 类型：传进来的东西只要有 draw() 就行。"""
    return shape.draw()


def probe_protocol() -> None:
    print(f"  render(Circle()) = {render(Circle())}")
    print(f"  render(Square()) = {render(Square())}")
    print("\n  Circle / Square 都没写 class Circle(Drawable)，却都能传进来。")
    print("  这就是「结构化类型」：长得像就算，不用声明。")

    print("\n  isinstance 也能过（因为加了 @runtime_checkable）：")
    print(f"    isinstance(Circle(), Drawable)  = {isinstance(Circle(), Drawable)}")
    print(f"    isinstance(Painter(), Drawable) = {isinstance(Painter(), Drawable)}")

    print("\n  但 runtime_checkable 只查「方法名在不在」，不查签名：")

    class WrongSignature:
        def draw(self, times: int) -> str:
            return "我参数不一样"

    print(
        f"    isinstance(WrongSignature(), Drawable) = {isinstance(WrongSignature(), Drawable)}"  # pyright: ignore[reportGeneralTypeIssues]  就是要演示名字对、签名不对也能过
    )
    print("    它是 True！真正的签名检查只在静态阶段（basedpyright）做。")


def main() -> None:
    print(f"{SEP} A. __str__ 与 __repr__ {SEP}")
    probe_str_repr()

    print(f"\n{SEP} B. 运算符重载 {SEP}")
    probe_operators()

    print(f"\n{SEP} C. 容器协议 {SEP}")
    probe_container_protocol()

    print(f"\n{SEP} D. super() 与 MRO {SEP}")
    probe_mro()

    print(f"\n{SEP} E. __slots__ {SEP}")
    probe_slots()

    print(f"\n{SEP} F. Protocol {SEP}")
    probe_protocol()


if __name__ == "__main__":
    main()
