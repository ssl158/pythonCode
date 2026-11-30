"""
01_probe_comprehensions.py —— 第十一课：推导式与解包（行为探针）

Python 版本要求：3.14
依赖：无（只用标准库）

用法：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 11-comprehensions/01_probe_comprehensions.py
"""

from collections.abc import Callable

SEP: str = "=" * 18


# ---------------------------------------------------------------- A. 四种推导式
def probe_four_kinds() -> None:
    print(SEP, "A. 四种推导式", SEP)
    nums = [1, 2, 3, 4, 5, 6]

    squares = [n * n for n in nums]
    print(f"  列表 [...]  [n*n for n in nums]        = {squares}")

    square_map = {n: n * n for n in nums}
    print(f"  字典 {{...}}  {{n: n*n for n in nums}}    = {square_map}")

    evens = {n for n in nums if n % 2 == 0}
    print(f"  集合 {{...}}  {{n for n in nums if 偶数}} = {evens}  <- 自动去重、无序")

    total = sum(n * n for n in nums)
    print(f"  生成器 (...)（省括号）= {total}  <- 不构造中间列表")

    print("\n  同一件事四种写法，选择判据：")
    print("    要索引/要长度     -> 列表")
    print("    要键值对          -> 字典")
    print("    要成员判断/去重   -> 集合")
    print("    只要遍历一次      -> 生成器（最省内存）")


# ---------------------------------------------------------------- B. if 的位置
def probe_if_position() -> None:
    print(SEP, "B. if 放前还是放后，语义完全不同", SEP)
    nums = [1, 2, 3, 4, 5, 6]

    filtered = [n * n for n in nums if n % 2 == 0]
    print(f"  for 之后：过滤   [n*n for n in nums if 偶数] = {filtered}")
    print("            长度变了，只留下满足条件的")

    mapped = ["偶" if n % 2 == 0 else "奇" for n in nums]
    print(f"  for 之前：变换   [偶 if ... else 奇 for n]   = {mapped}")
    print("            长度不变，每个元素都被改写")

    print("\n  for 之前只写 if 不写 else：")
    try:
        compile("[n * n if n % 2 == 0 for n in range(3)]", "<demo>", "eval")
    except SyntaxError as err:
        print(f"    SyntaxError: {err.msg}")
    print("    因为放在前面的是「表达式」，表达式必须有值，没有 else 就不知道该放什么")

    print("\n  所以记住：")
    print("    if 在 for 后 -> 过滤器（决定「要不要」）")
    print("    if 在 for 前 -> 三目表达式（决定「变成什么」），必须配 else")


# ---------------------------------------------------------------- C. 嵌套推导式
def probe_nested() -> None:
    print(SEP, "C. 嵌套推导式：顺序和写 for 循环一样", SEP)
    matrix = [[1, 2, 3], [4, 5, 6]]

    flat = [n for row in matrix for n in row]
    print(f"  matrix = {matrix}")
    print(f"  展平   [n for row in matrix for n in row] = {flat}")
    print("         读法：外层先写（row），内层后写（n），跟写两层 for 一个顺序")

    pairs = [(a, b) for a in [1, 2] for b in "xy"]
    print(f"\n  两两组合 [(a,b) for a in [1,2] for b in 'xy'] = {pairs}")

    transposed = [[row[i] for row in matrix] for i in range(3)]
    print(f"\n  转置   [[row[i] for row in matrix] for i in range(3)] = {transposed}")
    print("         嵌套推导式的执行顺序：右边的 for 是外层")

    print("\n  超过两层的建议改回普通 for 循环 —— 可读性下滑得很快")


# ---------------------------------------------------------------- D. 解包
def add3(a: int, b: int, c: int) -> int:
    return a + b + c


def probe_unpacking() -> None:
    print(SEP, "D. 解包：星号的两副面孔", SEP)

    a, b = 1, 2
    a, b = b, a
    print(f"  交换 a, b = b, a  -> a={a}, b={b}  <- 右边先算成一个元组")

    first, *rest = [10, 20, 30, 40]
    print(f"  first, *rest = [10,20,30,40]  -> first={first}, rest={rest}")

    head, *middle, tail = "abcd"
    print(
        f"  head, *middle, tail = 'abcd'  -> head={head!r}, middle={middle}, tail={tail!r}"
    )

    (x, y), z = (1, 2), 3
    print(f"  (x, y), z = (1, 2), 3        -> x={x}, y={y}, z={z}  <- 嵌套解包")

    print("\n  函数调用时的拆开（定义处是打包，调用处是拆包）：")
    args = [1, 2, 3]
    kwargs = {"a": 1, "b": 2, "c": 3}
    print(f"    add3(*[1,2,3])       = {add3(*args)}")
    print(f"    add3(**{{'a':1,'b':2,'c':3}}) = {add3(**kwargs)}")

    print("\n  字面量里的展开：")
    left, right = [1, 2], [3, 4]
    print(f"    [*left, *right]      = {[*left, *right]}   <- 新列表")
    print(f"    (*left, 99)          = {(*left, 99)}        <- 元组")
    d1, d2 = {"x": 1}, {"y": 2, "x": 999}
    merged = {**d1, **d2}
    print(f"    {{**d1, **d2}} = {merged}   <- 后者覆盖前者")
    print(f"    d1 | d2              = {d1 | d2}   <- 3.9+ 的字典合并运算符")


# ---------------------------------------------------------------- E. 海象运算符
def _try_int(text: str) -> int | None:
    try:
        return int(text)
    except ValueError:
        return None


def get_value() -> str:
    return "有值"


def probe_walrus() -> None:
    print(SEP, "E. 海象运算符 :=", SEP)
    print("  没有 := 时，要么写两遍，要么先赋个临时变量：")
    print("    data = get_value()")
    print("    if data: ...")

    if data := get_value():
        print(
            f"  有 := 后，赋值和判断一句话：if (data := get_value()) -> data={data!r}"
        )

    print("\n  它在推导式里特别有用（避免算两次）：")
    lines = ["  a  ", "   ", " b "]
    cleaned = [s for line in lines if (s := line.strip())]
    print(f"    [s for line in lines if (s := line.strip())] = {cleaned}")
    print("    不写 := 的话，要么 strip 两次，要么退回普通 for 循环")

    values = ["12", "abc", "34"]
    parsed = [(num, num**2) for v in values if (num := _try_int(v)) is not None]
    print(f"    解析成功再算平方：{parsed}")

    print("\n  注意：(data := x) 外面的括号是必须的，不然 if 的语法会歧义")


# ---------------------------------------------------------------- F. 两个坑
def probe_pitfalls() -> None:
    print(SEP, "F. 两个坑", SEP)

    print("  ① 推导式的循环变量不会泄漏（Python 3 特性，Python 2 会泄漏）：")
    _ = [n for n in range(3)]
    print("     跑完 [n for n in range(3)] 后再引用 n：", end="")
    try:
        print(n)  # pyright: ignore[reportUndefinedVariable]
    except NameError:
        print("NameError（干净，Python 2 里这里会是 2）")

    print("\n  ② lambda 在推导式里会延迟绑定，拿走的是「最后一次」的值：")
    funcs = [lambda: i for i in range(3)]  # noqa: B023  这里就是要演示这个坑
    got = [f() for f in funcs]
    print(f"     [lambda: i for i in range(3)] 逐个调用 = {got}   <- 全是 2")
    print("     原因：lambda 体在调用时才读 i，而那时循环早结束了")

    fixed: list[Callable[[], int]] = [lambda i=i: i for i in range(3)]
    got_fixed = [f() for f in fixed]
    print(f"     修法一（默认参数锁值）：[lambda i=i: i ...] = {got_fixed}")

    def make(k: int) -> Callable[[], int]:
        return lambda: k

    via_factory = [make(k) for k in range(3)]
    print(f"     修法二（工厂函数建闭包）：{[f() for f in via_factory]}")


def main() -> None:
    probe_four_kinds()
    probe_if_position()
    probe_nested()
    probe_unpacking()
    probe_walrus()
    probe_pitfalls()


if __name__ == "__main__":
    main()
