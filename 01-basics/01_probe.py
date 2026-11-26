"""
01_probe.py —— Python 行为探针（用来「看现象」，不是成品代码）

Python 版本要求：3.14（本机 3.14.10 实测）
依赖：无，纯标准库

运行方式（任选其一）：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 01-basics/01_probe.py

    # 或先激活虚拟环境
    source .venv/Scripts/activate      # Git Bash
    .venv\\Scripts\\Activate.ps1        # PowerShell
    python 01-basics/01_probe.py
"""

from typing import Any

SEP: str = "=" * 12


def show(title: str) -> None:
    """打一条分隔线，方便对照输出。"""
    print(f"\n{SEP} {title} {SEP}")


# --------------------------------------------------------- A. 变量是标签，不是盒子
def probe_binding() -> None:
    show("A. 变量是标签，不是盒子")

    tags: list[str] = ["前端", "Python"]
    alias = tags  # 没有复制，只是又贴了一张标签
    alias.append("TypeScript")

    print(f"tags  = {tags}")
    print(f"alias = {alias}")
    print(f"tags is alias ? {tags is alias}")
    print(f"id(tags) = {id(tags)} / id(alias) = {id(alias)}")

    copied = tags.copy()  # 显式复制
    copied.append("Vue")
    print(f"\n复制后 tags   = {tags}")
    print(f"复制后 copied = {copied}")
    print(f"tags is copied ? {tags is copied}")


# ------------------------------------------------ B. 类型标注运行时不检查
def probe_annotation() -> None:
    show("B. 类型标注只是「登记信息」，运行时不拦你")

    def add(a: int, b: int) -> int:
        return a + b

    print(f"add(1, 2)        = {add(1, 2)}")
    print(f"函数上登记的注解：{add.__annotations__}")

    # 下面故意把 add 当成「接受任意参数」的可调用对象来用。
    # 之所以能这么绕过去，正是因为注解只是「登记信息」，解释器压根不读它。
    # 注意：Any 不是推荐写法，这里纯粹是为了把「运行时不检查」演示出来。
    loose: Any = add

    print(f"\nloose('1', '2')  = {loose('1', '2')!r}   <- 没报错，变字符串拼接了")
    print(f"loose([1], [2])  = {loose([1], [2])}     <- 列表也能加")
    print("真正会拦你的是 basedpyright（编辑器），不是 Python（解释器）。")


# ------------------------------------------------ C. 真值判断跟 JS 反过来
def probe_truthiness() -> None:
    show("C. 空容器是 False（JS 里 Boolean([]) 是 true！）")

    empties: list[object] = [[], {}, (), "", 0, 0.0, None]
    for value in empties:
        print(f"bool({value!r:<6}) = {bool(value)}")

    print("\n对照 JS：Boolean([]) === true，Boolean({}) === true")
    print("Python：bool([]) 就是 False —— 所以 if not items: 是惯用写法")


# ------------------------------------------------ D. 除法与取模的符号语义
def probe_division() -> None:
    show("D. / 是浮点除法，// 向下取整，% 跟 JS 符号相反")

    print(f"7  /  2      = {7 / 2}        <- 永远 float，不是 3")
    print(f"7  // 2      = {7 // 2}        <- 向下取整")
    print(f"-7 /  2      = {-7 / 2}")
    print(f"-7 // 2      = {-7 // 2}       <- floor(-3.5) = -4，不是 -3")
    print(f"int(-7 / 2)  = {int(-7 / 2)}        <- int() 才是向零截断")
    print(f"-7 % 2       = {-7 % 2}        <- JS 得 -1，Python 跟除数同号")
    print(f"2 ** 10      = {2**10}      <- ** 是幂（这点和 JS 一样）")
    print("注意：Python 没有 ++ / --，写 count += 1")


# ------------------------------------------------ E. f-string
def probe_fstring() -> None:
    show("E. f-string 对应 JS 的模板字符串")

    name: str = "前端"
    score: float = 92.5
    print(f"{name} 的分数是 {score:.1f}")
    print(f"补零：{7:03d} / 百分比：{0.876:.1%} / 千分位：{1234567:,}")


# ------------------------------------------------ F. is 与 ==
def probe_identity() -> None:
    show("F. is 比身份，== 比值")

    a, b = 256, 256
    c = int("257")
    d = int("257")

    print(f"256 is 256      -> {a is b}    <- -5~256 有整数缓存")
    print(f"int('257') is int('257') -> {c is d}    <- 每次新建对象")
    print(f"c == d          -> {c == d}    <- 判值永远用 ==")
    print("\n结论：判值用 ==，判 None 才用 is None")


if __name__ == "__main__":
    probe_binding()
    probe_annotation()
    probe_truthiness()
    probe_division()
    probe_fstring()
    probe_identity()
