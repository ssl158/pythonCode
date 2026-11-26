"""
practice_02.py —— 第一课练习
Python 版本要求:3.14
依赖
"""


def describe_score(name: str, score: float) -> str:
    """返回 '前端 得分 92.5 分，即 92.5%' 这种格式（保留 1 位小数）"""
    if not name:
        return "缺少姓名"
    if score < 60:
        return "不及格"
    return f"{name} 得分 {score:.1f} 分，即 {score:.1f}%"


def split_duration(total_seconds: int) -> str:
    """把 3725 秒拆成 '1h 2m 5s'，只用 // 和 %，不准用 divmod"""
    if total_seconds < 0:
        raise ValueError("秒数不应小于零")
    hour: int = total_seconds // (60 * 60)
    minute: int = (total_seconds % 3600) // 60
    second: int = total_seconds % 60
    return f"{hour}h {minute}m {second}s"


def main() -> None:
    print(describe_score(name="前端", score=10.23))
    print(describe_score(name="前端", score=92.5))
    print(describe_score(name="前端", score=100))
    print(describe_score(name="前端", score=60))
    print(describe_score(name="", score=100))
    print(split_duration(3725))
    try:
        print(split_duration(-3725))
    except ValueError as err:
        print(f"[捕获] {type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
