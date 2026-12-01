"""practice_11.py —— 第十一课练习
Python 版本要求：3.14
依赖：无（只用标准库）
"""

from functools import reduce


def _to_int(text: str) -> int | None:
    """转换失败返回None,不抛异常"""
    try:
        return int(text.strip())
    except ValueError:
        return None


def index_by_id(users: list[dict[str, object]]) -> dict[object, dict[str, object]]:
    """把用户列表变成{id:user}，要求用字典推导式"""
    return {user["id"]: user for user in users}


def flatten(matrix: list[list[int]]) -> list[int]:
    """展平二维列表,要求用嵌套推导式,空输入返回[]"""
    if not matrix:
        return []
    return [x for row in matrix for x in row]


def parse_numbers(raw: list[str]) -> list[int]:
    """把能转成数字的挑出来转成int,跳过失败的,
    要求: 一个推导式解决: 用海象运算符避免转换两次"""
    return [num for raw_text in raw if (num := _to_int(raw_text)) is not None]


def merge_configs(*configs: dict[str, int]) -> dict[str, int]:
    """按顺序合并多个配置，后面的覆盖前面的。
    要求：函数签名用 *configs 收，合并时用 {**a, **b}，不许用 .update()。
    空参数返回 {}。"""
    if not configs:
        return {}

    def merge(d1: dict[str, int], d2: dict[str, int]) -> dict[str, int]:
        return {**d1, **d2}

    return reduce(merge, configs)
    # return {k: v for config in configs for k, v in config.items()}


def split_head_tail(items: list[str]) -> tuple[str, list[str], str]:
    """拆成 (第一个, 中间列表, 最后一个)。要求用星号解包。
    少于 2 个元素时让 Python 自然抛 ValueError（别自己写 if）。"""
    head, *middle, tail = items
    return head, middle, tail


def main() -> None:
    print(index_by_id([{"id": 1, "n": "a"}, {"id": 2, "n": "b"}]))
    print(index_by_id([{"id": 1, "n": "a"}, {"id": 1, "n": "b"}]))
    print(flatten([[1, 2], [3], []]))
    print(flatten([]))
    print(parse_numbers([" 12 ", "abc", " 34 "]))
    print(parse_numbers(["0"]))
    print(parse_numbers([]))
    print(merge_configs({"a": 1}, {"b": 2}, {"a": 3}))
    print(merge_configs())
    print(split_head_tail(["a", "b", "c", "d"]))
    try:
        split_head_tail(["a"])
    except ValueError as err:
        print(f"ValueError:{err}")


if __name__ == "__main__":
    main()
