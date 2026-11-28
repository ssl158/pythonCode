"""
01_probe_errors.py —— 第九课：异常与文件 IO（行为探针）

Python 版本要求：3.14
依赖：无（只用标准库）

用法：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 09-errors-io/01_probe_errors.py
"""

import contextlib
import time
from pathlib import Path
from typing import Self

SEP: str = "=" * 18
TMP_DIR: Path = Path(__file__).parent / "_tmp_probe"


# ---------------------------------------------------------------- D 段要用到的异常体系
class AppError(Exception):
    """本模块所有业务异常的基类。"""


class ValidationError(AppError):
    """输入不合法。"""


class NotFoundError(AppError):
    """找不到资源。"""


def find_user(user_id: int) -> dict[str, str]:
    raise NotFoundError(f"用户 {user_id} 不存在")


def check_name(name: str) -> None:
    if not name:
        raise ValidationError("名字不能为空")


# ---------------------------------------------------------------- A. 四件套
def early_return() -> str:
    try:
        return "try 里的返回值"
    finally:
        print("      （finally 在 return 真正生效之前跑了）")


def probe_four_pieces() -> None:
    print(SEP, "A. try/except/else/finally 的执行顺序", SEP)

    print("\n  ① 全程没出错：")
    try:
        print("      try")
        total = 1 + 1
    except ValueError:
        print("      except（不会执行）")
    else:
        print(f"      else，total = {total}")
    finally:
        print("      finally")

    print("\n  ② try 里抛异常：")
    try:
        print("      try")
        raise ValueError("故意抛的")
    except ValueError as err:
        print(f"      except：{err}")
    else:
        print("      else（不会执行）")
    finally:
        print("      finally")

    print("\n  ③ finally 在 return 面前也执行：")
    print(f"      返回值 = {early_return()}")
    print("      -> else 只管「有没有异常」，finally 管「无论如何」")


# ---------------------------------------------------------------- B. finally 吞异常
def probe_finally_swallow() -> None:
    print(SEP, "B. finally 里的 return 会吞掉异常", SEP)

    def swallow() -> str:
        try:
            raise ValueError("这个异常本该往上冒")
        finally:
            return "finally 的返回值赢了"  # noqa: B012  # pyright: ignore

    print(f"  swallow() = {swallow()}")
    print("  没有 traceback，程序继续往下跑 —— 异常凭空消失了。")
    print()
    print("  原因：return 的求值顺序是「先算出返回值，再执行 finally」。")
    print("        finally 里的 return 直接结束函数，把还在飞的那个异常丢了。")
    print("        break / continue 同理，所以 ruff 的 B012 专门查这个。")
    print("        这条规则至今没有语法级警告，只能靠人或者 lint 兜住。")


# ---------------------------------------------------------------- C. 异常层级
def probe_exception_tree() -> None:
    print(SEP, "C. BaseException 与 Exception", SEP)
    print("  这几个是 Exception 的子类吗：")
    for cls in (KeyboardInterrupt, SystemExit, GeneratorExit):
        flag = issubclass(cls, Exception)
        print(f"      {cls.__name__:18} -> {flag}")

    print("\n  所以 except Exception 抓不到 Ctrl+C 和 sys.exit —— 这是特性，不是 bug：")
    try:
        raise SystemExit("模拟 sys.exit(1)")
    except Exception:  # noqa: BLE001
        print("      except Exception 抓到了（不该发生）")
    except BaseException as err:  # noqa: BLE001  这里故意宽捕一次，为了看它抓得到什么
        print(f"      except BaseException 抓到了：{err!r}")

    print("\n  结论：业务代码写 except Exception，永远别写裸 except:")


# ---------------------------------------------------------------- D. 自定义异常
def probe_custom_exceptions() -> None:
    print(SEP, "D. 自定义异常与 raise from", SEP)
    print("  继承树（用一个基类兜住所有业务异常）：")
    for cls in (ValidationError, NotFoundError):
        print(f"      {cls.__name__:18} -> {cls.__mro__[1].__name__} -> Exception")

    print("\n  ① 调用方只写一行，就能统一处理：")
    for call in (lambda: find_user(42), lambda: check_name("")):
        try:
            call()
        except AppError as err:
            print(f"      抓到 {type(err).__name__}: {err}")

    print("\n  ② raise from 保留因果链：")
    try:
        try:
            find_user(42)
        except NotFoundError as err:
            raise ValidationError("注册失败：用户不存在") from err
    except ValidationError as err:
        print(f"      外层：{type(err).__name__}: {err}")
        print(f"      __cause__：{type(err.__cause__).__name__}: {err.__cause__}")
    print("      -> traceback 里两条异常都会出现，读的人能看到真正的原因")


# ---------------------------------------------------------------- E. with
class Timer:
    """最简单的上下文管理器：靠 __enter__ / __exit__ 两个方法。"""

    def __init__(self, label: str) -> None:
        self.label = label
        self.elapsed_ms = 0.0
        self._start = 0.0

    def __enter__(self) -> Self:
        self._start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: object,
    ) -> bool:
        self.elapsed_ms = (time.perf_counter() - self._start) * 1000
        print(f"      [{self.label}] 耗时 {self.elapsed_ms:.2f} ms")
        if exc_type is not None:
            print(f"      [{self.label}] 离开时发现异常 {exc_type.__name__}: {exc}")
        return False  # 返回 False = 不吞异常，让它继续往上抛


def probe_context_manager() -> None:
    print(SEP, "E. with 上下文管理器", SEP)

    print("\n  ① 正常退出：")
    with Timer("正常") as t:
        time.sleep(0.01)
    print(f"      离开 with 之后还能读 t.elapsed_ms = {t.elapsed_ms:.2f}")

    print("\n  ② 里面抛异常，__exit__ 照样被调用：")
    t2 = Timer("出错")
    try:
        with t2:
            raise RuntimeError("块里的错")
    except RuntimeError as err:
        print(f"      外层接住了：{err}")
    print(f"      t2.elapsed_ms = {t2.elapsed_ms:.2f}（异常路径也记了时间）")

    print("\n  ③ contextlib.suppress 只吃掉指定类型：")
    with contextlib.suppress(FileNotFoundError):
        (TMP_DIR / "不存在.txt").read_text(encoding="utf-8")
    print("      FileNotFoundError 被吃掉了，程序继续往下")

    try:
        with contextlib.suppress(FileNotFoundError):
            raise ValueError("ValueError 不在 suppress 名单里")
    except ValueError as err:
        print(f"      但 ValueError 会穿过去：{err}")


# ---------------------------------------------------------------- F. 文件 IO
def probe_file_io() -> None:
    print(SEP, "F. pathlib 读写与编码", SEP)
    TMP_DIR.mkdir(exist_ok=True)
    target = TMP_DIR / "note.txt"

    target.write_text("第一行：Python 3.14\n第二行：中文测试\n", encoding="utf-8")
    print(f"  写入 {target.name}，{target.stat().st_size} 字节")
    print(f"  按 utf-8 读回：{target.read_text(encoding='utf-8').splitlines()}")

    print("\n  故意用错编码读（这就是 encoding 一个都不能省的原因）：")
    try:
        target.read_text(encoding="gbk")
    except UnicodeDecodeError as err:
        print(f"      UnicodeDecodeError: {err.reason}")
        print(f"      （位置 {err.start}-{err.end}，那次读取就断了）")

    print("\n  Path 上直接能用的常用属性：")
    print(f"      exists() = {target.exists()}")
    print(f"      suffix   = {target.suffix!r}")
    print(f"      stem     = {target.stem!r}")
    print(f"      parent   = {target.parent.name!r}")

    target.unlink()
    TMP_DIR.rmdir()
    print("\n  临时文件已清理")


def main() -> None:
    probe_four_pieces()
    probe_finally_swallow()
    probe_exception_tree()
    probe_custom_exceptions()
    probe_context_manager()
    probe_file_io()


if __name__ == "__main__":
    main()
