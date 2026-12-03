"""test_practice_12.py —— 第十三课练习：给 Temperature / Ring 补测试

跑法：
    cd /d/frontend/Code/Python
    .venv/Scripts/python.exe -m pytest 12-oop-advanced/test_practice_12.py -v

Python 版本要求：3.14
依赖：pytest
"""

import pytest
from practice_12 import Ring, Temperature


def test_str_format() -> None:
    assert str(Temperature(25)) == "25.0°C"


def test_repr_format() -> None:
    assert repr(Temperature(25)) == "Temperature(celsius=25.0)"


def test_exact_equality() -> None:
    assert Temperature(25) == Temperature(25)


def test_not_equality() -> None:
    assert Temperature(25) != Temperature(26)


def test_sort() -> None:
    assert sorted(
        [Temperature(3), Temperature(2), Temperature(10), Temperature(1)]
    ) == [Temperature(1), Temperature(2), Temperature(3), Temperature(10)]


def test_cross_type_comparison() -> None:
    assert Temperature(25) != 25


def test_addition() -> None:
    assert Temperature(20) + Temperature(5) == Temperature(25)


def test_hash() -> None:
    assert Temperature(25) in {Temperature(25)}


@pytest.mark.parametrize(
    ("content", "expected_len", "expected_first"),
    [("ab", 2, "a"), ("abc", 3, "a"), ("abcd", 3, "b"), ("abcdef", 3, "d")],
)
def test_add_cover(
    empty_ring: Ring, content: str, expected_len: int, expected_first: str
) -> None:
    for i in content:
        empty_ring.push(i)
    assert len(empty_ring) == expected_len
    assert empty_ring[0] == expected_first


def test_slice_up(empty_ring: Ring) -> None:
    for c in "abc":
        empty_ring.push(c)
    assert isinstance(empty_ring[0:2], list)


def test_ring_rejects_zero_capacity() -> None:
    with pytest.raises(ValueError):
        Ring(0)
