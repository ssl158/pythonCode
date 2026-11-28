"""practice_09.py —— 第九课练习
Python 版本要求:3.14
依赖：无(只用标准库)
"""

import json
import shutil
from pathlib import Path

from types import TracebackType


class ConfigError(Exception):
    """所有配置相关异常的基类."""


class ConfigNotFoundError(ConfigError):
    """配置文件不存在"""


class ConfigFormatError(ConfigError):
    """文件内容不是合法的配置"""


def read_config(path: Path) -> dict[str, str]:
    """读JSON配置

    - 文件不存在     -> ConfigNotFoundError
    - JSON 解析失败  -> ConfigFormatError 且 _cause_ 必须是原始的
                        json.JSONDecodeError (消息里要提到实际类型)
    - 顶层不是 dict  -> ConfigFormatError (消息里要提到实际类型)
    - 正常           -> 返回 dict [str,str]
    """
    try:
        with open(path, 'r', encoding="utf-8") as f:
            result = json.load(f)
    except json.JSONDecodeError as err:
        raise ConfigFormatError("文件内容不是合法的配置") from err
    except FileNotFoundError as err:
        raise ConfigNotFoundError("配置文件不存在") from err
    if not isinstance(result, dict):
        raise ConfigFormatError(f"文件内容不是dict,是{type(result)}")
    return result


class TempDir:
    """上下文管理器: 进入时创建目录, 退出时递归删除 (有没有异常都删).
    用法:
        with TempDir(Path("xxx")) as d:
            (d / "a.txt").write_text("hi",encoding = "utf-8")
        # 出了 with,xxx 整个目录没了
    """

    def __init__(self, path: Path) -> None:
        self.path = path

    def __enter__(self) -> Path:
        self.path.mkdir(exist_ok=True)
        return self.path

    def __exit__(
            self,
            exc_type: type[BaseException] | None,
            exc_val: BaseException | None,
            exc_tb: TracebackType | None
    ) -> bool:
        shutil.rmtree(self.path, ignore_errors=True)
        return False


def safe_divide(a: float, b: float) -> float:
    """要求用 try/except/else 结构：
    - b == 0 时不要自己 raise，让它自然抛 ZeroDivisionError
    - 成功时在 else 里打印一句 "a / b = 结果"
    """
    try:
        result = a / b
    except ZeroDivisionError as err:
        print(f"记录:{err}")
        raise
    else:
        print(f"a / b = {result}")
        return result


TMP: Path = Path(__file__).parent


def main() -> None:
    for call in (lambda: read_config(TMP / "demo-missing.json"), lambda: read_config(TMP / "demo.json"),
                 lambda: print(read_config(TMP / "demo1.json")), lambda: print(read_config(TMP / "demo2.json"))):
        try:
            call()
        except ConfigError as err:
            print(f"抓到 {type(err).__name__}:{err}")
            print(f"__cause__:{type(err.__cause__).__name__}: {err.__cause__}")
    with TempDir(TMP / "demo") as d:
        (d / "a.txt").write_text("hi", encoding="utf-8")
        print(d.exists())
    print(d.exists())
    try:
        with TempDir(TMP / "demo") as d:
            raise RuntimeError("抛出的RuntimeError")
        print(d.exists())
    except RuntimeError as err:
        print(f"RuntimeError:{err}")
    safe_divide(6, 3)
    safe_divide(1, 0)


if __name__ == "__main__":
    main()
