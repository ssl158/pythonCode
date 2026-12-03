"""❗ 这个文件里的测试是【故意失败】的。

用途：让你看清 pytest 的失败报告长什么样 —— 它比 assert 强在哪。

单独跑它（别和 test_calc.py 一起跑，不然一片红）：
    cd /d/frontend/Code/Python
    .venv/Scripts/python.exe -m pytest 13-pytest/test_intentional_fail.py -v

Python 版本要求：3.14
依赖：pytest
"""

import pytest


def test_will_pass() -> None:
    assert 1 * 1 == 2


def test_will_fail() -> None:
    """断言失败: pytest 会把 [期望值,实际值] 拆开给你看"""
    got = 2 + 2
    expected = 5
    assert got == expected, f"期望 {expected},实际 {got}"


def test_error_inside_body() -> None:
    """函数体内抛非 AssertionError 的异常 ---- 仍然算 FAILED,不是 ERROR."""
    data: dict[str, int] = {}
    value = data["missing"]
    assert value


@pytest.fixture
def broken_fixture() -> None:
    """准备阶段就炸  ---- 这种叫做 ERROR"""
    raise RecursionError("我在 fixture 里炸了")


def test_uses_broken_fixture(borken_fixture: None) -> None:
    """fixture 挂了,测试函数根本没有机会执行"""
    assert True
