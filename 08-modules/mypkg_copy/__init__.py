"""mypake_copy --- 第八课演示的最小包的抄写练习

Python 版本要求:3.14
依赖: 无

这个文件就是[包]的标志: 目录里有 __init__.py,Python 才会把它当成普通包
它自己的顶层代码在 `import mypkg_copy` 时会执行一次
"""

#  __all__ 里列出的名字必须真的在模块命名空间里存在,所以先把子模块导进来.
# 副作用: import mypkg_copy 会连锁加载 models 和 utils
# 真实项目慎用这种写法 ------ 会让 [只是想要一个小工具] 的人付全包启动的代价

from . import models, utils

__all__ = ["models", "utils"]
__version__ = "0.1.0"

print(f"[mypkg] __init__.py 被执行了,__name__ = {__name__!r}")
