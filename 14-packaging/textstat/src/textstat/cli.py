"""命令行入口。

**只在 cli 这一层读文件、解析参数、打印** —— 业务逻辑全在 counter.py 里。
这条分界线是能写测试的前提：counter 的测试不需要造文件。
"""

import argparse
import sys
from pathlib import Path

from .counter import top_words, unique_word_count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textstat",
        description="统计文本里出现次数最多的词",
    )
    parser.add_argument("path", nargs="?", help="要统计的文件；不给则从标准输入读")
    parser.add_argument("-n", "--top", type=int, default=5, help="显示前几个（默认 5）")
    parser.add_argument("--unique", action="store_true", help="不同单词总数")
    return parser


def main(argv: list[str] | None = None) -> int:
    """返回退出码。0 = 成功，非 0 = 出错（和 shell 约定一致）。"""
    args = build_parser().parse_args(argv)

    try:
        if args.path is None:
            text = sys.stdin.read()
        else:
            # 显式 encoding：3.14 在 Windows 上默认还是 GBK
            text = Path(args.path).read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"文件不存在：{args.path}", file=sys.stderr)
        return 1
    except UnicodeDecodeError as err:
        print(f"文件不是 UTF-8：{err}", file=sys.stderr)
        return 1
    if args.unique:
        print(unique_word_count(text))
        return 0

    results = top_words(text, args.top)
    if not results:
        print("没有可统计的词", file=sys.stderr)
        return 0

    width = max(len(word) for word, _ in results)
    for word, count in results:
        print(f"{word:<{width}}  {count}")
    return 0
