"""todoapi —— 第十五课示例应用。

故意**不**在这里 import app：导入包就会创建 FastAPI 实例、加载路由，
这种副作用不该发生在「只是想用一下 __version__」的时候。
"""

__version__ = "0.1.0"

__all__ = ["__version__"]
