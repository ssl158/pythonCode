from decimal import Decimal, InvalidOperation
from dataclasses import dataclass

SEP = '=' * 10


@dataclass()
class Good:
    name: str
    price: float
    num: int

    def update_good(self, **keyword):
        if keyword['price'] is not None:
            self.price = keyword['price']
        if keyword['num'] is not None:
            self.num = keyword['num']

    def __str__(self):
        return f"|{self.name:^10}|{self.price:^10}|{self.num:^10}|"


class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_good(self):
        name = input("商品名(直接回车退出操作):")
        if not name:
            return
        for good in self.cart:
            if good.name == name:
                raise ValueError(f"商品{name}已存在")
        try:
            price = float(input("价格:").strip())
        except ValueError:
            raise ValueError("价格必须是数字")
        if price < 0:
            raise ValueError("价格不能小于零")

        try:
            num = int(input("数量:").strip())
        except ValueError:
            raise ValueError("数量必须是整数")
        if num < 0:
            raise ValueError("数量不能小于零")

        self.cart.append(Good(name, price, num))
        print("添加成功!!!")

    def update_good(self):
        name = input("商品名(直接回车退出操作):")
        if not name:
            return
        for good in self.cart:
            if good.name == name:
                try:
                    price = float(input("价格:").strip())
                except ValueError:
                    raise ValueError("价格必须是数字")
                if price < 0:
                    raise ValueError("价格不能小于零")

                try:
                    num = int(input("数量:").strip())
                except ValueError:
                    raise ValueError("数量必须是整数")
                if num < 0:
                    raise ValueError("数量不能小于零")
                good.update_good(price=price, num=num)
                print("修改成功!!!")
                break
        else:
            raise ValueError("商品不存在")

    def del_good(self):
        name = input("商品名(直接回车退出操作):")
        if not name:
            return
        for good in self.cart:
            if good.name == name:
                self.cart.remove(good)
                print(f"商品{name}已被删除")
                break
        else:
            raise ValueError("商品不存在")

    def get_good(self):
        name = input("商品名(直接回车退出操作):")
        if not name:
            return
        for good in self.cart:
            if good.name == name:
                print(f"|{'商品名':^10}|{'价格':^10}|{'数量':^10}|")
                print(good)
                break
        else:
            raise ValueError("商品不存在")

    def get_card(self):
        if not self.cart:
            print("暂无商品,请先添加")
            return
        print(f"|{'商品名':^10}|{'价格':^10}|{'数量':^10}|")
        for good in self.cart:
            print(good)

    def carry(self):
        print(f"{SEP} 欢迎进入购物车 {SEP}")
        print("指令 '1' 添加商品")
        print("指令 '2' 修改商品")
        print("指令 '3' 删除商品")
        print("指令 '4' 查看指定商品")
        print("指令 '5' 查看购物车")
        print("指令 '6' 退出购物车")

        while True:
            try:
                instruct = int(input("请输入指令:"))
            except ValueError as err:
                print(f"ValueError:{err}")
                continue

            try:
                match instruct:
                    case 1:
                        self.add_good()
                    case 2:
                        self.update_good()
                    case 3:
                        self.del_good()
                    case 4:
                        self.get_good()
                    case 5:
                        self.get_card()
                    case 6:
                        print("已退出购物车")
                        break
                    case _:
                        print("请输入指令1 - 6")
            except ValueError as err:
                print(f"ValueError:{err}")
            except Exception as err:
                print(f"{type(err).__name__}:{err}")


g = ShoppingCart()

g.carry()
