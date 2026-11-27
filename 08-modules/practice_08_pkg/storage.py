import json
from pathlib import Path

from .text_utils import word_freq


def analyze_file(path: Path) -> dict[str, int]:
    """读文件（显式 encoding="utf-8"）→ 统计 → 返回 dict。"""
    with open(path, "r", encoding="utf-8") as f:
        return word_freq(f.read())


def save_stats(path: Path, stats: dict[str, int]) -> None:
    """把 stats 写成 JSON：中文不转义、缩进 2 格、utf-8。"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)


def load_stats(path: Path) -> dict[str, int]:
    """读回 JSON。文件不存在让它自然抛 FileNotFoundError，别吞异常。"""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
