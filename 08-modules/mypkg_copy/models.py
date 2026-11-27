"""models ------- 演示 [包内的相对导入]

Python 版本要求：3.14
依赖：无

注意  `from .utils import ...` 里的那个点: 它表示 [同一个包内]
只有这个模块被当做mypkg.models 导入时才有效.
如果你直接 `python mypkg/models.py`,Python不知道它在哪个包里,会报ImportError.
"""

from .utils import format_price


class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price

    def label(self) -> str:
        return f"{self.name} {format_price(self.price)}"


if __name__ == "__main__":
    print(Product("键盘", 199.0).label())
