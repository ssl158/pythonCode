"""
01_probe_modules_copy.py -------- 第八课: 模块,包与标准库(行为探针)的抄写练习

Python 版本要求：3.14
依赖：无（只用标准库）

注意：本文件依赖同目录下的 mypkg_copy/ 和 demo_name_guard_copy.py，
      必须在 08-modules 目录下（或把它加进 sys.path）运行。
"""

import importlib
import json
import subprocess
import sys
from collections import Counter, defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path

import mypkg_copy
from mypkg_copy.models import Product
from mypkg_copy.utils import format_price

SEP: str = "=" * 18
HERE: Path = Path(__file__).parent


def run_script(script: Path) -> str:
    """用当前解释器跑一个子脚本,返回 stdout 与 stderr 合并后的文本."""
    proc = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    return (proc.stdout + proc.stderr).strip()


def probe_import_runs_code() -> None:
    print(SEP, "A. import 会执行模块顶层代码", SEP)
    print("")
