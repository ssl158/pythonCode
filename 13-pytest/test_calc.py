"""第十三课：pytest 的六种基本写法。

跑法：
    cd /d/frontend/Code/Python
    .venv/Scripts/python.exe -m pytest 13-pytest/test_calc.py -v

Python 版本要求：3.14
依赖：pytest
"""

import pytest
from calc import Cart, add, average, divide

# ---------- ① 最朴素的形态：函数名以 test_ 开头就是测试 ----------


def test_add_basic() -> None:
    assert add(1, 2) == 3


def test_add_float_needs_approx() -> None:
    """0.1 + 0.2 在浮点里不等于 0.3，必须用 approx。"""
    assert add(0.1, 0.2) != 0.3
    assert add(0.1, 0.2) == pytest.approx(0.3)


# ---------- ② 断言异常 ----------


def test_divide_by_zero() -> None:
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_divide_by_zero_message() -> None:
    """match 用的是 re.search，不是完全相等。"""
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(1, 0)


def test_average_empty_raises() -> None:
    with pytest.raises(ValueError, match="空列表"):
        average([])


# ---------- ③ parametrize：一份代码跑多个用例 ----------


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (1.5, 2.5, 4.0),
    ],
)
def test_add_cases(a: float, b: float, expected: float) -> None:
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 2, 3], 2.0),
        ([5], 5.0),
        ([-1, 1], 0.0),
    ],
)
def test_average_cases(nums: list[float], expected: float) -> None:
    assert average(nums) == pytest.approx(expected)


# ---------- ④ fixture：准备数据，pytest 自动注入 ----------


def test_empty_cart_starts_at_zero(empty_cart: Cart) -> None:
    assert len(empty_cart) == 0
    assert empty_cart.total() == 0.0


def test_filled_cart_total(filled_cart: Cart) -> None:
    assert len(filled_cart) == 2
    assert filled_cart.total() == pytest.approx(199.0 + 89.0 * 2)


def test_fixture_is_fresh_each_time(empty_cart: Cart) -> None:
    """如果 fixture 的作用域是全局的，这条测试会被别的测试污染。"""
    empty_cart.add("笔", 5.0)
    assert len(empty_cart) == 1


# ---------- ⑤ fixture 与 parametrize 组合 ----------


@pytest.mark.parametrize(
    ("name", "price", "qty", "expected"),
    [
        ("A", 10.0, 1, 10.0),
        ("B", 10.0, 3, 30.0),
        ("C", 0.0, 5, 0.0),
    ],
)
def test_cart_add_variants(
    empty_cart: Cart,
    name: str,
    price: float,
    qty: int,
    expected: float,
) -> None:
    empty_cart.add(name, price, qty)
    assert empty_cart.total() == pytest.approx(expected)


# ---------- ⑥ 非法输入也要测 ----------


@pytest.mark.parametrize("bad_price", [-1.0, -0.01])
def test_cart_rejects_negative_price(empty_cart: Cart, bad_price: float) -> None:
    with pytest.raises(ValueError, match="价格不能为负"):
        empty_cart.add("X", bad_price)


def test_cart_rejects_zero_qty(empty_cart: Cart) -> None:
    with pytest.raises(ValueError, match="数量必须大于 0"):
        empty_cart.add("X", 1.0, 0)
