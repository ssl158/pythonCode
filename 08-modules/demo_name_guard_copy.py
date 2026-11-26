"""demo_name_guard_copy.py ------- 用来看 __name__ 在两种跑法下的取值

Python 版本要求：3.14
依赖：无

两种跑法:
    1. python demo_name_guard.py  -> 直接运行
    2. 被别的模块 import          -> 当做模块
"""

print(f"[demo_name_guard] 顶层代码执行了, __name__ = {__name__!r}")

if __name__ == "__main__":
    print("[demo_name_guard] 我是被 [直接运行] 的,所以这里是脚本入口")
else:
    print("[demo_name_guard] 我是被 [当模块导入] 的,所以入口代码不执行")
