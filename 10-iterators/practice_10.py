"""
practice_10.py —— 第十课练习
Python 版本要求：3.14
依赖：无（只用标准库）
"""

from collections.abc import Iterable, Iterator
from itertools import count, islice
from pathlib import Path

TMP: Path = Path(__file__).parent


def read_non_empty(path: Path) -> Iterator[str]:
    """逐行读文件(显示 encoding="utf-8"),跳过空行和只有空白的行,
    要求用生成器实现: 不要先把所有行读进列表"""
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text:
                yield text


def take_n(items: Iterable[int], n: int) -> list[int]:
    """取前 n 个.
    - 必须能处理无限迭代对象 (比如 itertools.count()) , 不能卡死
    - n <= 0 返回空列表(注意: 负数不能直接丢给 islice)
    """
    if n <= 0:
        return []
    return list(islice(items, n))


def running_total(nums: Iterable[float]) -> Iterator[float]:
    """累计和:输入1,2,3 -> 产出 1.0,3.0,6.0 空输入产出空.
    要求用生成器实现"""
    total = 0.0
    for num in nums:
        total += num
        yield total


def main() -> None:
    result1 = read_non_empty(TMP / "testfile.txt")
    for value in result1:
        print(value)
    result2 = read_non_empty(TMP / "empty_file.txt")
    for value in result2:
        print(value)
    print(take_n(count(), 3))
    print(take_n([1, 2], 5))
    print(take_n([1, 2], 0))
    print(take_n([1, 2], -1))
    print(list(running_total([1, 2, 3])))
    a = running_total([])
    print(list(a))
    print(list(a))
    g = running_total([1, 2])
    print(list(g))
    print(list(g))


if __name__ == "__main__":
    main()
