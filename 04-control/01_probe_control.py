"""
01_probe_control.py —— 第四课：流程控制与循环的行为探针

Python 版本要求：3.10+（`match` 语法需要 3.10；本机 3.14.10 实测）
依赖：无，纯标准库
运行：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 04-control/01_probe_control.py
"""

SEP: str = "=" * 12


def show(title: str) -> None:
    print(f"\n{SEP} {title} {SEP}")


# ------------------------------------------------ A. 三元运算符顺序是反的
def probe_ternary() -> None:
    show("A. 三元运算符：判断在中间")

    score: int = 75

    # JS:  const label = score >= 60 ? "及格" : "不及格"
    label: str = "及格" if score >= 60 else "不及格"
    print(f'score={score} -> label = "{label}"')
    print("写法是： 值A if 条件 else 值B     <- 条件在中间，不是最前面")

    # 中文读法最接近： 「及格」如果 分数>=60 否则「不及格」
    grade: str = "优" if score >= 90 else "良" if score >= 60 else "差"
    print(f'\n嵌套三元：grade = "{grade}"')
    print("能写但别写：超过两层就该换 if/elif，否则半年后自己都读不懂")

    # 一个常见用途：给默认值
    nickname: str = ""
    display: str = nickname or "匿名"
    print(f'\n空字符串兜底：display = "{display}"   <- 用的是 or 的特性，不是三元')


# ------------------------------------------------ B. for 的两种形态
def probe_for() -> None:
    show("B. for 有两种形态，对应 JS 的两个不同循环")

    langs: list[str] = ["html", "css", "js"]

    print("① for x in 容器:       <- 对应 JS 的 for...of")
    for lang in langs:
        print(f"    {lang}", end="  ")
    print()

    print("\n② for i in range(n):   <- 对应 JS 的传统 for(let i=0;i<n;i++)")
    for i in range(3):
        print(f"    i={i}", end="  ")
    print()

    print("\nrange 的各种玩法（注意都是左闭右开）：")
    print(f"  list(range(5))         = {list(range(5))}")
    print(f"  list(range(1, 6))      = {list(range(1, 6))}")
    print(f"  list(range(1, 10, 2))  = {list(range(1, 10, 2))}")
    print(f"  list(range(5, 0, -1))  = {list(range(5, 0, -1))}   <- 倒着来")

    print("\nrange 本身不是列表！")
    print(f"  range(3)      = {range(3)}")
    print(f"  type(range(3)) = {type(range(3)).__name__}   <- 是个惰性对象，要用时才算")

    print("\nJS 对照：")
    print("  for (const x of list)    ->  for x in list")
    print("  for (let i = 0; i < n; i++) ->  for i in range(n)")
    print("  for (const k in obj)     ->  for k in dict（但拿的是键，见第三课）")


# ------------------------------------------------ C. enumerate 与 zip
def probe_enum_zip() -> None:
    show("C. enumerate 和 zip —— JS 里得手写的两个东西")

    names: list[str] = ["小明", "小红", "小刚"]

    print("enumerate 默认从 0 开始：")
    for idx, name in enumerate(names):
        print(f"    {idx}: {name}")

    print("\nenumerate 可以指定起点（做表格编号很方便）：")
    for idx, name in enumerate(names, start=1):
        print(f"    第 {idx} 名: {name}")

    print("\nzip 把两个列表并排拉链：")
    scores: list[int] = [88, 95, 79]
    for name, score in zip(names, scores):
        print(f"    {name} -> {score}")

    print("\n不匹配时按短的截断：")
    print(f"  list(zip([1, 2, 3], 'ab')) = {list(zip([1, 2, 3], 'ab'))}")

    print("\nJS 对照：")
    print("  names.forEach((v, i) => ...)  /  names.entries()   ->  enumerate(names)")
    print("  手写 while + 双下标                                  ->  zip(a, b)")


# ------------------------------------------------ D. for...else
def probe_for_else() -> None:
    show("D. for...else —— JS 里完全没有的东西")

    def find(nums: list[int], target: int) -> str:
        for n in nums:
            if n == target:
                print(f"    找到了 {target}，break 出去")
                break
        else:
            # 注意：这个 else 属于 for，不属于 if！
            print(f"    循环完整跑完都没 break -> 说明没找到 {target}")
        return "结束"

    print("查找 3：")
    find([1, 2, 3, 4], 3)

    print("\n查找 9：")
    find([1, 2, 3, 4], 9)

    print("\n关键：else 在【循环正常结束、没被 break 打断】时执行")
    print("JS 里同样的逻辑要用一个 flag 变量：let found = false; ...")


# ------------------------------------------------ E. 循环里改列表的坑
def probe_mutate() -> None:
    show("E. 边遍历边删除 —— 会漏掉元素")

    nums: list[int] = [1, 2, 2, 3, 2]
    print(f"原始 = {nums}")
    print("目标：删掉所有 2")

    naive: list[int] = [1, 2, 2, 3, 2]
    for n in naive:
        if n == 2:
            naive.remove(n)
    print(f"\n边遍历边 remove -> {naive}   <- 还剩一个 2，没删干净")

    print("\n为什么：remove 之后后面的元素整体前移，")
    print("        但迭代器的下标继续往后走，于是跳过了一个元素")

    fixed: list[int] = [n for n in nums if n != 2]
    print(f"\n正确做法（列表推导式）  -> {fixed}")

    # 另一种做法：倒序遍历
    backward: list[int] = [1, 2, 2, 3, 2]
    for i in range(len(backward) - 1, -1, -1):
        if backward[i] == 2:
            backward.pop(i)
    print(f"倒序遍历删除            -> {backward}")


# ------------------------------------------------ F. match / case
def probe_match() -> None:
    show("F. match/case（3.10+）—— 像 switch，但不是 switch")

    def handle(command: str) -> str:
        match command:
            case "start":
                return "启动"
            case "stop" | "halt":
                return "停止（两个值共用一个分支）"
            case _:
                return "未知命令"

    for cmd in ("start", "stop", "halt", "foo"):
        print(f'    "{cmd}" -> {handle(cmd)}')

    print("\n和 JS switch 的三个差别：")
    print("  1. 不用写 break，没有 fallthrough（不会漏下去）")
    print("  2. 一个分支可以匹配多个值：case 'a' | 'b':")
    print("  3. 还能按【结构】匹配（解包元组/字典），switch 做不到")


if __name__ == "__main__":
    probe_ternary()
    probe_for()
    probe_enum_zip()
    probe_for_else()
    probe_mutate()
    probe_match()
