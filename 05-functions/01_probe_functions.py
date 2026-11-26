"""
01_probe_functions.py —— 第五课：函数进阶的行为探针

Python 版本要求：3.10+（`list[str] | None` 联合类型标注需要 3.10；本机 3.14.10 实测）
依赖：无，纯标准库
运行：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 05-functions/01_probe_functions.py
"""

from collections.abc import Callable

SEP: str = "=" * 12


def show(title: str) -> None:
    print(f"\n{SEP} {title} {SEP}")


# ------------------------------------------------ A. 可变默认参数（重灾区）
def probe_mutable_default() -> None:
    show("A. 可变默认参数 —— 默认值只算一次，所有调用共用")

    def add_item(item: str, bucket: list[str] = []) -> list[str]:  # noqa: B006
        bucket.append(item)
        return bucket

    print(f"第一次 add_item('a') -> {add_item('a')}")
    print(f"第二次 add_item('b') -> {add_item('b')}   <- 上次的结果还在！")
    print(f"第三次 add_item('c') -> {add_item('c')}")

    print("\n看一眼默认值本身：")
    print(f"  add_item.__defaults__ = {add_item.__defaults__}")
    print("  <- 那个 list 就是函数对象身上挂着的同一个对象")

    print("\n正确写法：默认用 None，函数体里再造新列表")
    print("  def add_item(item, bucket=None):")
    print("      if bucket is None:")
    print("          bucket = []")

    def add_item_ok(item: str, bucket: list[str] | None = None) -> list[str]:
        if bucket is None:
            bucket = []
        bucket.append(item)
        return bucket

    print(f"\n  修好后 add_item_ok('a') -> {add_item_ok('a')}")
    print(f"  修好后 add_item_ok('b') -> {add_item_ok('b')}   <- 干净了")
    print(f"  add_item_ok.__defaults__ = {add_item_ok.__defaults__}   <- 存的是 None")

    print("\n为什么 Python 这么设计：默认值写在 def 语句里，")
    print("def 只执行一次 -> 那个 [] 只被创建一次 -> 之后每次调用都拿同一个")


# ------------------------------------------------ B. *args 与 **kwargs
def probe_varargs() -> None:
    show("B. *args 是元组，**kwargs 是字典")

    def total(*numbers: int) -> int:
        print(f"    收到 numbers = {numbers}  类型: {type(numbers).__name__}")
        return sum(numbers)

    print(f"total(1, 2, 3) = {total(1, 2, 3)}")
    print(f"total()        = {total()}   <- 没有参数时是空元组")

    def build(tag: str, **attrs: str) -> str:
        print(f"    attrs = {attrs}  类型: {type(attrs).__name__}")
        body = " ".join(f'{k}="{v}"' for k, v in attrs.items())
        return f"<{tag} {body}></{tag}>"

    print(f"\nbuild('div', id='x', class_='y') = {build('div', id='x', class_='y')}")

    print("\n* 和 ** 在【调用】时是反过来用的（拆包）：")
    nums: list[int] = [1, 2, 3]
    info: dict[str, str] = {"id": "x", "class_": "y"}
    print(f"  total(*nums)        = {total(*nums)}")
    print(f"  build('div', **info) = {build('div', **info)}")

    print("\nJS 对照：")
    print("  function f(...args)      ->  def f(*args)    但 Python 拿到的是【元组】")
    print("  f(...arr)                ->  f(*arr)")
    print("  { ...obj }               ->  f(**obj)   只能用在函数调用上")


# ------------------------------------------------ C. 作用域 LEGB
def probe_scope() -> None:
    show("C. 作用域：想改外层变量得声明 nonlocal / global")

    outer: str = "我在模块层"

    def read_only() -> str:
        return outer

    print(f"读外层变量：{read_only()}   <- 不需要声明")

    def read_then_assign() -> str:
        try:
            first_line = f"函数内第一行读到 outer = {outer}"  # noqa: F823
            outer = "我在函数里"  # noqa: F841  <- 这句赋值本身就是要演示的东西，别删
            return first_line
        except UnboundLocalError as err:
            return f"UnboundLocalError: {err}"

    print(f"\n先读后赋值：{read_then_assign()}")
    print("  <- 函数里只要有赋值语句，outer 在整个函数内就是局部变量了，")
    print("     所以第一行读它时还没赋值 -> 直接 UnboundLocalError")
    print(f"  函数外 outer 还是：{outer}   <- 完全没变")

    print("\n想改外层变量必须声明 nonlocal（外层是模块级才用 global）：")
    count: int = 0

    def increment() -> None:
        nonlocal count
        count += 1

    increment()
    increment()
    print(f"  nonlocal count 累加两次 -> {count}")

    print("\n闭包场景用 nonlocal（只作用到最近的外层函数）：")

    def make_counter(start: int = 0) -> Callable[[], int]:
        n: int = start

        def inner() -> int:
            nonlocal n
            n += 1
            return n

        return inner

    c1 = make_counter()
    c2 = make_counter(100)
    print(f"  c1() = {c1()}, c1() = {c1()}, c1() = {c1()}")
    print(f"  c2() = {c2()}   <- 每个闭包有自己的 n，互不干扰")

    print("\nLEGB：Local -> Enclosing -> Global -> Builtin，由内向外找")


# ------------------------------------------------ D. lambda 的局限
def probe_lambda() -> None:
    show("D. lambda 只能写一个表达式")

    double: Callable[[int], int] = lambda x: x * 2
    print(f"double(21) = {double(21)}")

    people: list[dict[str, object]] = [
        {"name": "小明", "score": 88},
        {"name": "小红", "score": 95},
        {"name": "小刚", "score": 79},
    ]
    ranked = sorted(people, key=lambda p: p["score"], reverse=True)
    print("\n按分数排序（lambda 最常见的用途）：")
    for p in ranked:
        print(f"  {p['name']}: {p['score']}")

    print("\n做不了的事：")
    print("  lambda x: y = x * 2     <- 不能赋值")
    print("  lambda x: if x: ...     <- 不能写语句")
    print("  lambda x: return x      <- 不能 return")
    print("\nJS 箭头函数能写多行，Python lambda 一行都不能多")
    print("稍复杂就用 def，没人会因为 lambda 短而觉得你厉害")


# ------------------------------------------------ E. 参数限定符 / 与 *
def probe_param_kinds() -> None:
    show("E. / 和 * 强制参数的传递方式")

    def report(a: int, /, b: int, *, c: int) -> str:
        return f"a={a}, b={b}, c={c}"

    print(f"report(1, 2, c=3)      = {report(1, 2, c=3)}")

    print("\n各种错误传法的结果：")
    try:
        report(a=1, b=2, c=3)  # type: ignore[call-arg]
    except TypeError as err:
        print(f"  report(a=1,...)  -> TypeError: {err}")

    try:
        report(1, 2, 3)  # type: ignore[call-arg]
    except TypeError as err:
        print(f"  report(1, 2, 3)  -> TypeError: {err}")

    print("\n规则：")
    print("  / 前面的参数只能按位置传（3.8+）")
    print("  * 后面的参数只能按关键字传")
    print("  JS 完全没有这个能力")


if __name__ == "__main__":
    probe_mutable_default()
    probe_varargs()
    probe_scope()
    probe_lambda()
    probe_param_kinds()
