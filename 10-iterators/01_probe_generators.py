"""
01_probe_generators.py —— 第十课：迭代器与生成器（行为探针）

Python 版本要求：3.14
依赖：无（只用标准库）

用法：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 10-iterators/01_probe_generators.py
"""

import sys
from collections.abc import Iterator
from itertools import chain, count, groupby, islice, takewhile

SEP: str = "=" * 18


# ---------------------------------------------------------------- A. 迭代协议
def probe_iter_protocol() -> None:
    print(SEP, "A. for 循环的真相：iter() + next()", SEP)
    nums = [1, 2, 3]
    it = iter(nums)
    print(f"  iter([1, 2, 3]) 返回：{type(it).__name__}")
    print(f"    next(it) -> {next(it)}")
    print(f"    next(it) -> {next(it)}")
    print(f"    next(it) -> {next(it)}")
    try:
        next(it)
    except StopIteration:
        print("    next(it) -> StopIteration   <- for 就是靠它停下来的")

    print("\n  所以 for x in obj 等价于：")
    print("    it = iter(obj)")
    print("    while True:")
    print("        try: x = next(it)")
    print("        except StopIteration: break")
    print("        ...循环体...")

    print(f"\n  列表本身没有 __next__：{hasattr(list, '__next__')}")
    print(f"  但它有 __iter__：    {hasattr(list, '__iter__')}")
    print(f"  迭代器两者都有：     {hasattr(type(it), '__next__')}")


# ---------------------------------------------------------------- B. 自己实现迭代协议
class Countdown:
    """手写迭代协议，对应 JS 的 [Symbol.iterator]。"""

    def __init__(self, start: int) -> None:
        self.start = start
        self.current = start

    def __iter__(self) -> Countdown:
        self.current = self.start  # 每次 for 都从头发
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def probe_custom_iterator() -> None:
    print(SEP, "B. 自己实现迭代协议", SEP)
    print("  for 只要能拿到 __iter__ 和 __next__，就认：")
    for n in Countdown(3):
        print(f"    {n}")

    print("\n  坑：__iter__ 返回 self 时，状态在对象上，两轮 for 会互相干扰。")
    cd = Countdown(3)
    first = list(cd)
    second = list(cd)
    print(f"    第一轮 {first}，第二轮 {second}   <- 因为我每次都在 __iter__ 里重置了")
    print("    如果去掉重置那行，第二轮就会是空的。")


# ---------------------------------------------------------------- C. 生成器
def countdown_gen(n: int) -> Iterator[int]:
    print(f"  [生成器开始执行，n={n}]")
    while n > 0:
        yield n
        n -= 1
    print("  [生成器结束]")


def probe_generator() -> None:
    print(SEP, "C. 生成器函数：yield 会冻结状态", SEP)
    print("  调用生成器函数，函数体一行都不会执行：")
    gen = countdown_gen(3)
    print(f"    gen = countdown_gen(3)  ->  type = {type(gen).__name__}")
    print("    （上面没有 [生成器开始执行]，因为函数体还没跑）")
    print("\n  开始消费才真正跑：")
    for value in gen:
        print(f"    yield 出 {value}")
    print("\n  关键：yield 是「暂停并交出一个值」，下次 next() 从暂停处继续。")


# ---------------------------------------------------------------- D. 只能消费一次
def probe_single_use() -> None:
    print(SEP, "D. 生成器只能消费一次", SEP)
    gen = (x * 2 for x in range(3))
    print(f"  第一次 list(gen) = {list(gen)}")
    print(f"  第二次 list(gen) = {list(gen)}   <- 空了")
    print()
    print("  生成器是「一次性管道」，走完就干了。要重复用就存列表：")
    saved = [x * 2 for x in range(3)]
    print(f"    saved 第一次 = {saved}")
    print(f"    saved 第二次 = {saved}")

    print("\n  也不能索引和取长度：")
    probe = (x for x in range(3))
    try:
        probe[0]  # type: ignore[index]
    except TypeError as err:
        print(f"    gen[0] -> TypeError: {err}")
    print(f"    hasattr(gen, '__len__') = {hasattr(probe, '__len__')}")


# ---------------------------------------------------------------- E. 惰性求值
def probe_memory() -> None:
    print(SEP, "E. 列表推导式 vs 生成器表达式", SEP)
    n = 100_000
    as_list = [x * 2 for x in range(n)]
    as_gen = (x * 2 for x in range(n))
    size_list = sys.getsizeof(as_list)
    size_gen = sys.getsizeof(as_gen)
    print(f"  列表推导式 [...]：{size_list:>10,} 字节（先全算出来存着）")
    print(f"  生成器表达式 (...) ：{size_gen:>6,} 字节（只存当前位置）")
    print(f"  差距约 {size_list / size_gen:.0f} 倍，而且 n 再大，生成器还是这么大。")

    print("\n  函数调用里可以省掉括号：")
    print(f"    sum(x * 2 for x in range(5)) = {sum(x * 2 for x in range(5))}")
    print("    （不用写成 sum([x * 2 for x in range(5)])，省一次列表构造）")


# ---------------------------------------------------------------- F. itertools
def naturals() -> Iterator[int]:
    """无限生成器：永远停不下来。"""
    n = 0
    while True:
        yield n
        n += 1


def probe_itertools() -> None:
    print(SEP, "F. itertools：处理惰性序列", SEP)

    print("  ① 无限生成器 + islice 截断：")
    print(f"    list(islice(naturals(), 5))      = {list(islice(naturals(), 5))}")
    print(f"    list(islice(naturals(), 2, 6))   = {list(islice(naturals(), 2, 6))}")

    print("\n  ② takewhile：一直取，直到条件不成立：")
    print("    list(takewhile(lambda x: x < 5, naturals())) = ", end="")
    print(list(takewhile(lambda x: x < 5, naturals())))

    print("\n  ③ count：无限等差数列：")
    print(f"    list(islice(count(10, 3), 4))    = {list(islice(count(10, 3), 4))}")

    print("\n  ④ chain：把多个序列接起来，不复制：")
    print(f"    list(chain([1, 2], 'ab', (9,)))  = {list(chain([1, 2], 'ab', (9,)))}")

    print("\n  ⑤ groupby：相邻同类才合并，所以必须先排序：")
    words = ["apple", "avocado", "banana", "blueberry", "cherry"]
    for letter, group in groupby(words, key=lambda w: w[0]):
        print(f"    {letter}: {list(group)}")
    unsorted_words = ["banana", "apple", "avocado"]
    print(f"    未排序的 {unsorted_words} 直接 groupby：", end="")
    print([(k, list(g)) for k, g in groupby(unsorted_words, key=lambda w: w[0])])


def main() -> None:
    probe_iter_protocol()
    probe_custom_iterator()
    probe_generator()
    probe_single_use()
    probe_memory()
    probe_itertools()


if __name__ == "__main__":
    main()
