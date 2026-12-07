"""textstat —— 极简词频统计工具。

这个 __init__.py 干两件事：
1. 把「对外的 API」集中导出（配 __all__ 告诉别人哪些是公开的）
2. 声明版本号
"""

from .cli import main
from .counter import longest_words, top_words, unique_word_count, word_freq

__version__ = "0.1.0"

__all__ = ["__version__", "longest_words", "main", "top_words", "unique_word_count", "word_freq"]
