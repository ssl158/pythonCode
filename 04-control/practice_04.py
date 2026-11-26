"""
practice_04.py —— 第四课练习
Python 版本要求:3.14
依赖
"""


def fizzbuzz(n: int) -> list[str]:
    """返回 1..n 的 FizzBuzz 结果列表。
    3 的倍数 -> 'Fizz'，5 的倍数 -> 'Buzz'，15 的倍数 -> 'FizzBuzz'，
    其余转成字符串。n <= 0 返回空列表。"""
    if n <= 0:
        return []
    result = []
    for i in range(1, n + 1):
        if i % 5 == 0 and i % 3 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def find_index(items: list[str], target: str) -> int:
    """返回 target 第一次出现的下标，找不到返回 -1。
    要求用 for...else 实现，不要用 list.index()。"""
    for i, item in enumerate(items):
        if item == target:
            break
    else:
        return -1
    return i


def pair_up(keys: list[str], values: list[int]) -> list[tuple[str, int]]:
    """把两个列表按位置配对成元组列表，长度按短的截断。"""
    return list(zip(keys, values))


def main() -> None:
    print(fizzbuzz(5))
    print(fizzbuzz(15)[-1])
    print(fizzbuzz(0))
    print(fizzbuzz(-10))
    print(find_index(["a", "b", "c"], "b"))
    print(find_index(["a"], "z"))
    print(find_index([], "z"))
    print(pair_up(["a", "b"], [1, 2]))
    print(pair_up(["a", "b", "c"], [1]))


if __name__ == "__main__":
    main()
