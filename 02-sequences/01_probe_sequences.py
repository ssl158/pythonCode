"""
01_probe_sequences.py —— 第二课：序列的行为探针

Python 版本要求：3.14（本机 3.14.10 实测）
依赖：无，纯标准库
运行：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 02-sequences/01_probe_sequences.py
"""

SEP: str = "=" * 12


def show(title: str) -> None:
    print(f"\n{SEP} {title} {SEP}")


# ------------------------------------------------ A. 负索引与切片
def probe_slice() -> None:
    show("A. 负索引与切片（JS 没有的东西）")

    langs: list[str] = ["html", "css", "js", "ts", "python"]

    print(f"langs          = {langs}")
    print(f"langs[-1]      = {langs[-1]:<8} <- JS 要写 langs.at(-1)")
    print(f"langs[-2:]     = {langs[-2:]}      <- 最后两个")
    print(f"langs[1:3]     = {langs[1:3]}    <- 左闭右开，不含 3")
    print(f"langs[:2]      = {langs[:2]}       <- 省略起点 = 从头")
    print(f"langs[2:]      = {langs[2:]}  <- 省略终点 = 到末尾")
    print(f"langs[::2]     = {langs[::2]}    <- 步长 2")
    print(f"langs[::-1]    = {langs[::-1]}  <- 反转（返回新列表）")

    print("\n越界对比：")
    print(f"  langs[1:100] = {langs[1:100]}   <- 切片不报错，自动截断")
    try:
        print(langs[100])
    except IndexError as err:
        print(f"  langs[100]   -> IndexError: {err}")


# ------------------------------------------------ B. 原地排序 vs 返回新列表
def probe_sort() -> None:
    show("B. sort() 原地改 / sorted() 返回新列表")

    nums: list[int] = [30, 10, 20]
    print(f"原始 nums        = {nums}")

    fresh: list[int] = sorted(nums)
    print(f"sorted(nums)     = {fresh}")
    print(f"之后 nums 变了吗？= {nums}    <- 没变")
    print(f"fresh is nums ?  = {fresh is nums}")

    nums.sort()
    print(f"\nnums.sort() 之后  = {nums}    <- 原对象被改了")
    print(f"sort() 的返回值   = {nums.sort()}    <- None，不是列表！")

    words: list[str] = ["banana", "apple", "Cherry"]
    print(f"\n原始              : {words}")
    print(f"默认排序(ASCII)   : {sorted(words)}")
    print(f"忽略大小写排序    : {sorted(words, key=str.lower)}")
    print("  <- 大写字母 ASCII 更小，'C' < 'a'，所以 Cherry 默认跑到最前")


# ------------------------------------------------ C. 元组：不可变
def probe_tuple() -> None:
    show("C. 元组一旦创建就改不了")

    point: tuple[int, int] = (3, 4)
    print(f"point      = {point}")
    print(f"point[0]   = {point[0]}")

    try:
        point[0] = 99  # type: ignore[misc]
    except TypeError as err:
        print(f"改它 -> TypeError: {err}")

    single: tuple[int, ...] = (1,)  # 注意那个逗号
    not_tuple = 1
    print(f"\n单元素元组 (1,) = {single}，类型 {type(single).__name__}")
    print(
        f"而 (1)          = {not_tuple}，类型 {type(not_tuple).__name__}  <- 只是加了括号的整数"
    )

    print("\n元组能当字典的键（因为不可变）：")
    grid: dict[tuple[int, int], str] = {(0, 0): "起点", (1, 2): "宝箱"}
    print(f"  grid[(1, 2)] = {grid[(1, 2)]}")


# ------------------------------------------------ D. 解包
def probe_unpack() -> None:
    show("D. 解包 —— 比 JS 的解构更放得开")

    a, b = 1, 2
    print(f"交换前 a={a}, b={b}")
    a, b = b, a
    print(f"交换后 a={a}, b={b}      <- JS 要写 [a, b] = [b, a]")

    first, *rest = ["前端", "Python", "Vue", "React"]
    print(f"\nfirst = {first}")
    print(f"rest  = {rest}   <- 星号收集剩下的，永远是 list")

    head, *middle, tail = [1, 2, 3, 4, 5]
    print(f"\nhead={head}, middle={middle}, tail={tail}")

    def min_max(nums: list[int]) -> tuple[int, int]:
        """Python 说「返回多个值」，其实是返回一个元组。"""
        return min(nums), max(nums)

    low, high = min_max([3, 1, 4, 1, 5])
    print(f"\nlow={low}, high={high}   <- 函数返回的其实是 tuple")


# ------------------------------------------------ E. 拼接 / 扩展 / 追加
def probe_combine() -> None:
    show("E. + / extend / append 三者完全不同")

    base: list[int] = [1, 2]
    print(f"起点 base = {base}")

    joined: list[int] = base + [3, 4]
    print(f"\nbase + [3, 4] = {joined}    <- 新建列表，base 不变")
    print(f"base 还是       = {base}")

    base.extend([5, 6])
    print(f"\nbase.extend([5, 6]) -> {base}   <- 原地把元素摊进去")

    base.append([7, 8])
    print(f"base.append([7, 8]) -> {base}   <- 整个列表当一个元素塞进去")

    print(f"最后一个元素的类型: {type(base[-1]).__name__}")

    # JS 对照
    print("\nJS 对照：")
    print("  [...a, ...b]     等价于 a + b")
    print("  a.push(...b)     等价于 a.extend(b)")
    print("  a.push(b)        等价于 a.append(b)")


# ------------------------------------------------ F. 浅拷贝陷阱
def probe_shallow() -> None:
    show("F. copy() 只复制第一层")

    matrix: list[list[int]] = [[1, 2], [3, 4]]
    shallow = matrix.copy()

    print(f"matrix  = {matrix}")
    print(f"shallow = {shallow}")
    print(f"shallow is matrix ? {shallow is matrix}      <- 外层确实是新对象")

    shallow[0].append(99)
    print("\n改了 shallow[0] 之后：")
    print(f"  matrix  = {matrix}    <- 里面那层被连带改了！")
    print(f"  shallow = {shallow}")
    print("  原因：外层是新列表，但里面的子列表还是原来那两个对象")


if __name__ == "__main__":
    probe_slice()
    probe_sort()
    probe_tuple()
    probe_unpack()
    probe_combine()
    probe_shallow()
