import argparse

from .core import slugify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="slugger", description="按条件格式化截取字符串"
    )
    parser.add_argument("text", nargs="?", help="要转换的字符串")
    parser.add_argument("-s", "--separator", default='-', help="分隔符,默认'-'")
    parser.add_argument('-m', '--max_length', default=None, type=int, help="最大长度")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.text is None:
        parser.error("请提供 text 参数")
    results = slugify(args.text, separator=args.separator, max_length=args.max_length)
    print(results)
    return 0
