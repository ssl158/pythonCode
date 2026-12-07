import re


def _strip_sep(s: str, sep: str) -> str:
    if not sep:
        return s
    while s.startswith(sep):
        s = s[len(sep):]
    while s.endswith(sep):
        s = s[: -len(sep)]
    return s


def _rstrip_sep(s: str, sep: str) -> str:
    if not sep:
        return s
    while s.endswith(sep):
        s = s[: -len(sep)]
    return s


def slugify(text: str, *, separator: str = "-", max_length: int | None = None) -> str:
    """
    1.转小写
    2.把连续的非字母数字字符替换成 1 个 separator
    3.去掉首尾的 separator
    4.若 max_length 不为 None：先截断到 max_length，再去掉尾部残留的 separator
    """
    result = re.sub(r"\W+", separator, text.lower())
    result = _strip_sep(result, separator)
    if max_length is not None:
        result = result[:max_length]
        result = _rstrip_sep(result, separator)
    return result
