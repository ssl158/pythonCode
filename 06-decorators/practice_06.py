"""
practice_06.py —— 第六课练习
Python 版本要求:3.14
依赖:无
"""

import functools
import time
from collections.abc import Callable


def timer[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    """打印 func.__name__ 和耗时（毫秒），原样返回 func 的返回值。"""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        cost = (time.perf_counter() - start) * 1000
        print(f" [timer] {func.__name__},耗时{cost:.2f}ms")
        return result

    return wrapper


@timer
def build_list(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total


def retry[**P, R](times: int) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """最多尝试 times 次。成功就返回结果；
    全部失败就抛出最后一次的异常。
    times <= 0 时抛 ValueError。"""
    if times <= 0:
        raise ValueError("times应该大于0")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            last_error: RuntimeError | None = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except RuntimeError as err:
                    last_error = err
            assert last_error is not None
            raise last_error

        return wrapper

    return decorator


def make_flaky(fail_times: int) -> Callable[[], str]:
    """造一个「前 fail_times 次抛异常、之后成功」的函数。"""
    state: dict[str, int] = {"n": 0}

    def flaky() -> str:
        state["n"] += 1
        if state["n"] <= fail_times:
            raise RuntimeError(f"第 {state['n']} 次失败")
        return f"第 {state['n']} 次成功"

    return flaky


def log_calls[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    """调用前打印函数名和收到的参数。"""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"函数名:{func.__name__},收到的参数:args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)

    return wrapper


@log_calls
def add(num1: float, num2: float) -> float:
    return num1 + num2


def main() -> None:

    build_list(1_000_000)
    _flaky1 = make_flaky(2)
    _flaky2 = make_flaky(5)

    @retry(3)
    def try_flaky1() -> str:
        return _flaky1()

    @retry(3)
    def try_flaky2() -> str:
        return _flaky2()

    print("结果1:", try_flaky1())
    try:
        print("结果2:", try_flaky2())
    except Exception as e:
        print(type(e).__name__, e)
    print(add(1, 2))


if __name__ == "__main__":
    main()
