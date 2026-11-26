"""
01_probe_dicts.py —— 第三课：字典与集合的行为探针

Python 版本要求：3.14（本机 3.14.10 实测）
依赖：无，纯标准库
运行：
    cd D:/frontend/Code/Python
    .venv/Scripts/python.exe 03-dicts-sets/01_probe_dicts.py
"""

SEP: str = "=" * 12


def show(title: str) -> None:
    print(f"\n{SEP} {title} {SEP}")


# ------------------------------------------------ A. 取不存在的键会怎样
def probe_access() -> None:
    show("A. 缺键是 KeyError，不是 undefined")

    user: dict[str, object] = {"name": "前端", "age": 3}

    print(f'user["name"]        = {user["name"]}')

    try:
        print(user["email"])
    except KeyError as err:
        print(
            f'user["email"]       -> KeyError: {err}   <- 注意 err 就是那个键本身，带引号'
        )

    print(f'user.get("email")   = {user.get("email")}          <- 不报错，给 None')
    print(f'user.get("email", "-") = {user.get("email", "-")}      <- 给个默认值')

    key = "name"
    print(
        f'\n"{key}" in user     = {key in user}             <- 判断的是【键】，不是值'
    )
    print(f'"前端" in user      = {"前端" in user}          <- 值不在里面，所以 False')


# ------------------------------------------------ B. 缺键时的两种补法
def probe_counts() -> None:
    show("B. 计数：get(k, 0) + 1 与 setdefault 两种流派")

    text = "the quick brown fox jumps over the lazy dog the end"
    words: list[str] = text.split()  # type: ignore[misc]

    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    print(f"用 get 计数：\n  {counts}")

    grouped: dict[int, list[str]] = {}
    for word in words:
        grouped.setdefault(len(word), []).append(word)
    print("\n用 setdefault 按长度分组（长度: 词）：")
    for length, group in sorted(grouped.items()):
        print(f"  {length}: {group}")

    print("\nsetdefault(len(word), []) 的意思是：")
    print("  这个键不存在 -> 先把默认值 [] 存进去，然后返回它")
    print("  这个键已存在 -> 直接返回已有的那个 list")
    print("  所以 .append() 作用在【字典里真实存在的那个 list】上")


# ------------------------------------------------ C. 遍历字典
def probe_iterate() -> None:
    show("C. 遍历：直接迭代拿到的是【键】")

    scores: dict[str, float] = {"语文": 88.0, "数学": 95.5, "英语": 79.0}

    print("for k in scores:")
    for subject in scores:
        print(f"  {subject}", end="  ")
    print("\n  <- 和 JS 的 for...in 一样是键，但 Python 没有 for...of 那种玩法")

    print("\nfor subject, score in scores.items():")
    for subject, score in scores.items():
        print(f"  {subject}: {score}")

    print(f"\nscores.keys()   = {list(scores.keys())}")
    print(f"scores.values() = {list(scores.values())}")
    print(f"scores.items()  = {list(scores.items())}")

    print("\n注意 items() 产出的是元组，所以能直接解包（第二课学的）")


# ------------------------------------------------ D. 什么能当键
def probe_key_type() -> None:
    show("D. 键必须是【可哈希】的，也就是不可变")

    grid: dict[tuple[int, int], str] = {(0, 0): "起点", (2, 3): "宝箱"}
    print(f"元组当键 OK  : grid[(2, 3)] = {grid[(2, 3)]}")

    bad: dict[object, str] = {}
    try:
        bad[[1, 2]] = "x"  # type: ignore[index]
    except TypeError as err:
        print(f"列表当键    -> TypeError: {err}")

    nums: dict[object, str] = {1: "整数键", 3.5: "浮点键", (1, 2): "元组键"}
    print(f"\n键类型可以混着来：{nums}")

    print("\nHashable 的判定标准：值不可变 -> 哈希值稳定 -> 才能放进哈希表")


# ------------------------------------------------ E. 集合
def probe_set() -> None:
    show("E. 集合：去重 + 集合运算")

    tags: list[str] = ["vue", "react", "vue", "python", "react"]
    unique: set[str] = set(tags)
    print(f"列表  = {tags}")
    print(f"转集合 = {unique}   <- 去重，但【顺序不保证】")

    a: set[str] = {"vue", "react", "ts"}
    b: set[str] = {"vue", "python"}

    print(f"\na = {a}")
    print(f"b = {b}")
    print(f"a | b  并集：{a | b}")
    print(f"a & b  交集：{a & b}")
    print(f"a - b  差集（在 a 不在 b）：{a - b}")
    print(f"a ^ b  对称差集（只在一个里）：{a ^ b}")

    print("\nJS 里同样的活得写：")
    print("  并集  new Set([...a, ...b])")
    print("  交集  new Set([...a].filter(x => b.has(x)))")
    print("  Python 一个符号搞定")

    print("\n空集合的陷阱：")
    print(f"  type({{}})      = {type({}).__name__}   <- 空字典！不是空集合")
    print(f"  type(set())    = {type(set()).__name__}     <- 空集合要这么写")


# ------------------------------------------------ F. 字典推导式
def probe_comprehension() -> None:
    show("F. 字典推导式 —— 列表推导式的兄弟")

    prices: dict[str, float] = {"apple": 5.0, "banana": 3.0, "cherry": 20.0}

    expensive: dict[str, float] = {
        name: price for name, price in prices.items() if price >= 5
    }
    print(f"原价   : {prices}")
    print(f"筛出 >= 5 的 : {expensive}")

    doubled: dict[str, float] = {name: price * 2 for name, price in prices.items()}
    print(f"全部翻倍: {doubled}")

    flipped: dict[float, str] = {price: name for name, price in prices.items()}
    print(f"键值对调: {flipped}")

    print("\nJS 对照：Object.fromEntries(Object.entries(prices).filter(...).map(...))")
    print("Python 一行：{k: v for k, v in prices.items() if ...}")


if __name__ == "__main__":
    probe_access()
    probe_counts()
    probe_iterate()
    probe_key_type()
    probe_set()
    probe_comprehension()
