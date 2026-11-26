"""
01_probe_decorators.py —— 第六课：装饰器的行为探针

Python 版本要求：3.9+（functools.cache 需要 3.9；本机 3.14.10 实测）
依赖：无，纯标准库
运行：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 06-decorators/01_probe_decorators.py
"""

import functools
import time
from collections.abc import Callable

SEP: str = "=" * 12


def show(title: str) -> None:
    print(f"\n{SEP} {title} {SEP}")


# ------------------------------------------------ A. 拆掉 @ 语法糖
def probe_desugar() -> None:
    show("A. @ 只是语法糖：f = deco(f)")

    def verbose(func: Callable[[], None]) -> Callable[[], None]:
        def wrapper() -> None:
            print("  [进入]")
            func()
            print("  [离开]")

        return wrapper

    @verbose
    def greet() -> None:
        print("  你好")

    print("调用 greet()：")
    greet()

    print(f"\ngreet.__name__ = {greet.__name__!r}   <- 连名字都变了！")
    print(f"greet 现在指向  = {greet.__name__} 这个内部函数，不是原来的 greet")

    print("\n手工展开 @verbose，得到完全一样的效果：")
    print("  def greet2(): ...")
    print("  greet2 = verbose(greet2)")

    def greet2() -> None:
        print("  你好")

    greet2 = verbose(greet2)
    greet2()

    print("\n结论：装饰器就是【接收函数、返回新函数】的普通函数。")


# ------------------------------------------------ B. functools.wraps
def probe_wraps() -> None:
    show("B. functools.wraps 把身份还回来")

    def bad(func: Callable[[], str]) -> Callable[[], str]:
        def wrapper() -> str:
            return func()

        return wrapper

    def good(func: Callable[[], str]) -> Callable[[], str]:
        @functools.wraps(func)
        def wrapper() -> str:
            return func()

        return wrapper

    @bad
    def f1() -> str:
        """这是 f1 的说明"""
        return "x"

    @good
    def f2() -> str:
        """这是 f2 的说明"""
        return "x"

    print(f"没加 wraps：__name__={f1.__name__!r}  __doc__={f1.__doc__!r}")
    print(f"加了 wraps：__name__={f2.__name__!r}  __doc__={f2.__doc__!r}")

    print("\n为什么重要：调试时看到的函数名、help() 里的说明、")
    print("FastAPI 的路由名、pytest 的测试名，全都靠 __name__")


# ------------------------------------------------ C. 带参数的装饰器
def probe_with_args() -> None:
    show("C. 带参数的装饰器 = 三层函数")

    def repeat(times: int) -> Callable[[Callable[..., str]], Callable[..., str]]:
        def decorator(func: Callable[..., str]) -> Callable[..., str]:
            @functools.wraps(func)
            def wrapper(*args: object, **kwargs: object) -> str:
                result: str = ""
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result

            return wrapper

        return decorator

    @repeat(3)
    def say(word: str) -> str:
        print(f"  {word}")
        return word

    print("调用 say('咕')：")
    print(f"返回值 = {say('咕')!r}")

    print("\n@repeat(3) 的拆解过程：")
    print("  第一步  repeat(3)         -> 返回 decorator")
    print("  第二步  decorator(say)    -> 返回 wrapper")
    print("  所以    @repeat(3) 等价于  say = repeat(3)(say)")

    print("\n三层各管什么：")
    print("  第 1 层 repeat(times)  接收【装饰器参数】")
    print("  第 2 层 decorator(func) 接收【被装饰的函数】")
    print("  第 3 层 wrapper(*args) 接收【调用时的实参】")


# ------------------------------------------------ D. 实战：计时器
def probe_timer() -> None:
    show("D. 实战：计时器")

    def timer(func: Callable[..., object]) -> Callable[..., object]:
        @functools.wraps(func)
        def wrapper(*args: object, **kwargs: object) -> object:
            start = time.perf_counter()
            result = func(*args, **kwargs)
            cost = (time.perf_counter() - start) * 1000
            print(f"  [timer] {func.__name__} 耗时 {cost:.3f} ms")
            return result

        return wrapper

    @timer
    def build_list(n: int) -> int:
        total = 0
        for i in range(n):
            total += i
        return total

    print(f"结果 = {build_list(1_000_000)}")
    print(f"结果 = {build_list(10)}")

    print("\n这就是装饰器最典型的用途：")
    print("  【不改函数本身】，给所有函数统一加一层行为")


# ------------------------------------------------ E. 标准库现成的
def probe_builtin() -> None:
    show("E. 标准库已经给你写好了不少")

    @functools.cache
    def fib(n: int) -> int:
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    start = time.perf_counter()
    value = fib(200)
    cost = time.perf_counter() - start
    print(f"  fib(200) = {value}")
    print(f"  耗时 {cost:.6f}s（靠缓存才做得到，裸递归要跑到天荒地老）")
    print(f"  缓存统计: {fib.cache_info()}")

    print("\n其他常用的（后面会逐个遇到）：")
    print("  @functools.cache        记忆化，递归/重复计算神器")
    print("  @functools.lru_cache    缓存但限容量")
    print("  @property               把方法伪装成属性（学类的时候讲）")
    print("  @staticmethod / @classmethod   类里用")
    print("  @dataclass              自动生成 __init__ / __repr__")
    print("  @app.get('/users')      FastAPI 的路由，本质也是装饰器")


if __name__ == "__main__":
    probe_desugar()
    probe_wraps()
    probe_with_args()
    probe_timer()
    probe_builtin()
