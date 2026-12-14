"""验证 Python 协程的惰性,Python 3.14, 只用标准库"""

import asyncio
import time


async def hello(name: str) -> None:
    print(f" [执行中] {name} 开始")
    await asyncio.sleep(0.1)
    print(f" [执行中] {name} 结束")


async def run_both() -> None:
    async with asyncio.TaskGroup() as tg:
        tg.create_task(hello("C"))
        tg.create_task(hello("D"))


async def main() -> None:
    print("1. 调用 async 函数，不 await：")
    coro = hello("A")
    print(f"   拿到 {type(coro).__name__}，但没有 [执行中] 输出")
    coro.close()  # 顺手消掉那条 RuntimeWarning（可选，见下）

    print("2. await 它：")
    await hello("B")

    print("3. 并发跑两个（gather）：")
    t0 = time.perf_counter()
    await asyncio.gather(hello("C"), hello("D"))
    concurrent = time.perf_counter() - t0
    print(f"   → 并发耗时 {concurrent:.3f}s")

    print("4. 串行跑两个（两个 await）：")
    t1 = time.perf_counter()
    await hello("E")
    await hello("F")
    serial = time.perf_counter() - t1
    print(f"   → 串行耗时 {serial:.3f}s")

    print(f"\n对比：并发 {concurrent:.3f}s vs 串行 {serial:.3f}s")


if __name__ == "__main__":
    asyncio.run(main())
