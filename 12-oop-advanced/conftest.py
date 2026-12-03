"""第十三课的作业共享 fixture。

Python 版本要求：3.14
依赖：pytest
"""

import pytest
from practice_12 import Ring


@pytest.fixture
def empty_ring() -> Ring:
    return Ring(3)
