"""第十三课的共享 fixture。

conftest.py 是个特殊文件名：pytest 会自动加载它，里面的 fixture
在【同目录及子目录】的所有测试里都能直接当参数用，不需要 import。

Python 版本要求：3.14
依赖：pytest
"""

import pytest
from calc import Cart


@pytest.fixture
def empty_cart() -> Cart:
    """每个用到它的测试都会拿到一个全新的空购物车。"""
    return Cart()


@pytest.fixture
def filled_cart() -> Cart:
    """预先装了东西的购物车。"""
    cart = Cart()
    cart.add("键盘", 199.0)
    cart.add("鼠标", 89.0, 2)
    return cart
