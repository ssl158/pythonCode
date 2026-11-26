"""
01_probe.py 的抄写练习代码
"""

from ast import alias
from typing import Any

SEP: str = "=" * 12


def show(title: str) -> None:
    """打一条分割线,方便对照输出"""
    print(f"\n{SEP} {title} {SEP}")


# -------------A.变量是标签,不是盒子
def probe_binding() -> None:
    show(title="A.变量是标签,不是盒子")

    tags: list[str] = ["前端", "Python"]
    alias: list[str] = tags
    alias.append("TypeScript")

    print(f"tags = {tags}")
    print(f"alias = {alias}")
    print(f"tags is alias ? {tags is alias}")
    print(f"id(tags) = {id(tags)} / id(alias) = {id(alias)}")
    copied: list[str] = tags.copy()  # 显式复制
    copied.append("Vue")
    print(f"\n复制后tags = {tags}")
    print(f"复制 copied = {copied}")
    print(f"tags is copied ? {tags is copied}")


# ------------B,类型标注运行时不检查
def probe_annotation() -> None:
    show(title="B.类型标注只是登记信息,运行时不拦")

    def add(a: int, b: int) -> int:
        return a + b

    print(f"add(1,2) = {add(a=1, b=2)}")
    print(f"函数上登记的注解: {add.__annotations__}")

    loose: Any = add

    print(f"\nloose('1','2') = {loose('1', '2')!r} <-没有报错,变字符串拼接了")
    print(f"loose([1],[2]) = {loose([1], [2])} <-列表也能加")
    print("真正会拦住你的是basedpyright(编辑器),不是Python(解释器)")


# C.真值判断和js反过来
def probe_truthiness() -> None:
    show(title="C,空容器时False(JS里Boolean([])是true!)")
    empties: list[object] = [[], {}, (), "", 0, 0.0, None]
    for value in empties:
        print(f"bool({value!r:<6}) = {bool(value)}")

    print("\n对照JS: Boolean([]) === true,Boolean({})===true")
    print("Python:bool([])就是False ------ 所以if not items: 是管用写法")


# -------------D.除法和取模的符号意义
def probe_division() -> None:
    show(title="D. /是浮点除法, // 向下取整, % 和js符号相反")

    print(f"7 / 2 = {7 / 2}   <-永远float,不是3")
    print(f"7 // 2 = {7 // 2}   <-向下取整")
    print(f"-7 / 2 = {-7 / 2}")
    print(f"-7 // 2 = {-7 // 2}   <-floor(-3.5) = -4,不是-3")
    print(f"int(-7 / 2) = {int(-7 / 2)}   <-int() 才是向0截断")
    print(f"-7 % 2 = {-7 % 2}   <-JS得 -1,Python和除数同号")
    print(f"2 ** 10 = {2**10}   <- ** 是幂(和JS一样)")
    print("注意:Python没有 ++ / -- ,写count += 1")


# ---------- E. f-string
def probe_fstring() -> None:
    show(title="E.f-string 对应 JS的模板字符串")

    name: str = "前端"
    score: float = 92.5
    print(f"{name} 的分数是 {score:.1f}")
    print(f"补零:{7:03d} / 百分比: {0.876:.1%} / 千分位: {1234567:,}")


# ------------- F.is 与 ==
def probe_identity() -> None:
    show(title="F. is 比身份,== 比值")

    a, b = 256, 256
    c: int = int("257")
    d: int = int("257")
    print(f"256 is 256  -> {a is b} <- -5~256有整数缓存")
    print(f"int('257') is int('257') -> {c is d} <-每次建新对象")
    print(f"c == d -> {c == d} <- 判值永远用==")


if __name__ == "__main__":
    probe_binding()
    probe_annotation()
    probe_truthiness()
    probe_division()
    probe_fstring()
    probe_identity()
