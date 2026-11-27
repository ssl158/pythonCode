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
    print("看这个程序最上面那行 [mypkg] ----- 它出现在 main() 之前.")
    print("因为 import 语句在模块顶部就执行了,而 import 一个包 = 执行它的 __init__.py")
    print()
    print(f"mypkg_copy.__version__ = {mypkg_copy.__version__}")
    print(f"mypkg_copy.__all__     = {mypkg_copy.__all__}")
    print()
    print("推论: 模块里所有顶层代码,被 import 时一定会跑一遍.")
    print("     所以 [只在直接运行时放行] 的代码, 必须放在 __name__ 守卫里.")


def probe_name_guard() -> None:
    print(SEP, "B. __name__ 的两种身份", SEP)
    print(f"当前这个文件的 __name__ = {__name__!r} <- 被直接运行,所以是 __main__")
    print()
    print("同一个 demo_name_guard_copy.py, 两种跑法:")

    print("\n ① 直接运行 python demo_name_guard_copy.py")
    for line in run_script(HERE / "demo_name_guard_copy.py").splitlines():
        print(f"    {line}")
    print("\n ② 被另一个模块 import (下面两行是模块自己打印的,没有缩进)")
    saved_path = list(sys.path)
    sys.path.insert(0, str(HERE))
    sys.modules.pop("demo_name_guard_copy", None)
    mod = importlib.import_module("demo_name_guard_copy")
    sys.path = saved_path
    sys.modules.pop("demo_name_guard_copy", None)
    print(f"    导入后拿到的模块对象: mod.__name__ = {mod.__name__!r}")
    print()
    print("结论: __name__ 是 [我以什么身份被加载] 的标签")
    print("     直接运行 -> '__main__'; 被 import -> 模块的真实名字")


def probe_package() -> None:
    print(SEP, "C. 模块是文件,包是目录", SEP)
    print(f"mypkg_copy.__file__ = {mypkg_copy.__file__}")
    print(f"mypkg_copy.__path__ = {list(mypkg_copy.__path__)}")
    print(f"有__path__ 说明它是包: {hasattr(mypkg_copy, '__path__')}")
    print()
    print(f"函数的归属模块: format_print.__module__ = {format_price.__module__!r}")
    print(f"类的归属模块:   Product.__module__      = {Product.__module__!r}")
    print()
    print("对照 JS: 一个 .py 文件 = 一个模块, 不用写 export 声明;")
    print("         目录 + __init__.py = 包, 作用类似 [目录里放 index.js]")


def probe_relative_import() -> None:
    print(SEP, "D. 相对导入:能导入,但是不能直接跑", SEP)
    product = Product("键盘", 199.0)
    print(f"Product('键盘', 199.0).lable() = {product.label()}")
    print("models.py 里写的是 from.utils import format_price -----")
    print("那个点表示 [同一个包内], 而不是 [当前目录].")
    print()
    print("但是如果直接运行那个文件呢?")
    out = run_script(HERE / "mypkg_copy" / "models.py")
    last_line = out.splitlines()[-1] if out else "(无输出)"
    print(f"    {last_line}")
    print()
    print("ImportError: attempted relative import with no known parent package")
    print("意思是: 我不知道自己在哪个包里,那个[点]无从解析.")
    print("所以带相对导入的文件只能被 import, 不能当脚本直接解析")


def probe_stdlib() -> None:
    print(SEP, "E. 几个必须认识的标准库", SEP)

    print("\n 1. pathlib ------- 代替 os.path 和字符串拼路径")
    p = HERE / "mypkg_copy" / "utils.py"
    print(f"    拼接:   HERE / 'mypkg_copy' / 'utils.py' = {p}")
    print(f"    文件名: p.name     = {p.name}")
    print(f"    后缀:   p.suffix   = {p.suffix}")
    print(f"    父目录: p.parent   = {p.parent}")
    print(f"    存在吗: p.exists() = {p.exists()}")

    print("\n 2.json ----- 和 JS 的 JSON 几乎一样, 只有一个坑")
    data: dict[str, object] = {"name": "键盘", "price": 199.0, "tags": ["外设"]}
    print(f"    默认 (ensure_ascii = True) : {json.dumps(data)}")
    print(f"    ensure_ascii=False 才有中文: {json.dumps(data, ensure_ascii=False)}")
    print(f"    loads 转回对象: {json.loads(json.dumps(data, ensure_ascii=False))}")

    print("\n 3.datetime ----- 不可变,运算靠 timedelta")
    fixed = datetime(2026, 11, 25, 12, 0, 0)
    print(f"    固定时间: {fixed}")
    print(f"    三天后:   {fixed + timedelta(3)}")
    print(f"    格式化:   {fixed:%Y-%m-%d %H:%M} <- strftime 的迷你语言")
    print("    注意: datetime.now() 拿的是 [本地时间且无时区], 跨时区要用")
    print("          datetime.now(UTC) (3.11+ 可以直接 from datetime import UTC)")

    print("\n 4. collections ----- 三个高频容器")
    words = ["to", "be", "or", "not", "to", "be", "to"]
    counts = Counter(words)
    print(f"    Counter 计数:   {counts}")
    print(f"    Counter 取前二: {counts.most_common(2)}")
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        groups[word[0]].append(word)
    print(f"    defaultdict 分组: {dict(groups)}")
    queue: deque[int] = deque([1, 2, 3], maxlen=3)
    queue.append(4)
    print(f"    deque 定长队列: {list(queue)} <- 满了自动从左侧丢弃")


def probe_sys_path() -> None:
    print(SEP, "F. import 去哪儿找模块", SEP)
    print("sys.path 的前几项 (import 就按这个顺序找) :")
    for i, entry in enumerate(sys.path[:4]):
        label = entry if entry else " (空字符串 = 当前工作目录)"
        print(f"    [{i}] {label}")
    print()
    print("对照npm: node 从当前文件往上逐层寻找 node_modules, 就近原则")
    print("         Python 只认 sys.path 里列出的位置, 不往上爬.")
    print("         所以 [没装却 import 得到] , 通常是因为正好在那个目录下")
    print()
    caches = sorted(HERE.rglob("__pycache__"))
    print(f"字节码缓存开关: sys.dont_write_bytecode = {sys.dont_write_bytecode}")
    if caches:
        print(f"项目里的 __pycache__ 目录: {len(caches)} 个")
        for cache in caches[:2]:
            pycs = sorted(cache.glob("*.pyc"))
            first = pycs[0].name if pycs else "(空)"
            print(f"     {cache.relative_to(HERE)}/{first}")
    else:
        print(
            "项目里没有找到 __pycache__ 因为环境变量 PYTHONDONTWRITEBYTECODE=1 被设上了"
        )
        print(
            "     在自己的终端里跑,通常会出现 mypkg_copy/__pycache__/*.cpython-314.pyc"
        )
        print("__pycache__ 是字节码缓存: 源码一改就失效重建,不用管,也别提交.")


def main() -> None:
    probe_import_runs_code()
    probe_name_guard()
    probe_package()
    probe_relative_import()
    probe_stdlib()
    probe_sys_path()


if __name__ == "__main__":
    main()
