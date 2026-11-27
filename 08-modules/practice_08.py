"""
practice_08.py ---- 第八课练习 入口文件
Python 版本要求：3.14
依赖：无（只用标准库）

依赖同目录下的practice_08_pkg
"""

from pathlib import Path

import practice_08_pkg
from practice_08_pkg import __version__
from practice_08_pkg.storage import analyze_file, load_stats, save_stats
from practice_08_pkg.text_utils import word_freq

TMP: Path = Path(__file__).parent / "demo-stats.json"
text_data = {"键盘": 12, "西瓜": 23}


def main() -> None:
    print(word_freq("To be or not to be"))
    print(word_freq(""))
    print(__version__)

    save_stats(TMP, text_data)
    print(load_stats(TMP) == text_data)
    try:
        analyze_file(Path(__file__).parent / "asd")
    except FileNotFoundError as err:
        print(f"FileNotFoundError:{err}")
    print(analyze_file(TMP))
    print(practice_08_pkg.__all__)


if __name__ == "__main__":
    main()
