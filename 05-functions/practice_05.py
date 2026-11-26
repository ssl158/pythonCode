"""
practice_05.py —— 第五课练习
Python 版本要求:3.14
依赖
"""

from collections.abc import Callable


def sum_all(*numbers: float) -> float:
    """任意个数字求和，无参数时返回 0。"""
    total: float = 0
    for i in numbers:
        total += i
    return total


def make_counter(start: int = 0) -> Callable[[], int]:
    """返回一个计数器函数，每次调用返回递增后的值。"""

    def counter() -> int:
        nonlocal start
        start += 1
        return start

    return counter


def tag(name: str, **attrs: str) -> str:
    """生成 HTML 标签，如 tag("div", id="x") -> '<div id="x"></div>'。
    attrs 为空时不能出现多余空格：tag("br") -> '<br></br>'"""
    body = "".join(f' {k}="{v}"' for k, v in attrs.items())
    return f"<{name}{body}></{name}>"


def collect_tags(item: str, bucket: list[str] | None = None) -> list[str]:
    """这个是【故意写错的版本】，你要把它改对：
    连续两次调用 collect_tags("a") 和 collect_tags("b")
    必须分别返回 ['a'] 和 ['b']，而不是 ['a'] 和 ['a','b']。
    """
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


def main() -> None:
    print(sum_all())
    print(sum_all(1, 2, 3))
    c = make_counter()
    d = make_counter()
    e = make_counter(100)
    f = make_counter(start=50)
    print(c())
    print(c())
    print(c())
    print(d())
    print(e())
    print(f())
    print(tag("div", id="x", c="ss"))
    print(tag("br"))
    print(collect_tags("a"))
    print(collect_tags("b"))


if __name__ == "__main__":
    main()
