from functools import reduce


def calculate_money(glis, coup, points, freight_charge):
    def count(li):
        return li["num"] * li['price']

    def gather(m1, m2):
        return m1 + m2

    total = reduce(gather, list(map(count, glis))) + freight_charge
    if total >= 5000:
        preferential_price = total
        usable_coupon = [item for item in coup if item["denomination"] < total]
        if usable_coupon:
            top = max(usable_coupon, key=lambda s: s["denomination"])
            preferential_price -= top["denomination"]
            print(f'可使用优惠劵"{top["name"]}",优惠金额{top["denomination"]}元')
        points_discount = points["amount"] // 100
        if points_discount > preferential_price:
            points_discount = int(preferential_price)
        print(f"您的积分余额为:{points["amount"]},可抵消{points_discount}元")
        preferential_price -= points_discount
        print(f"原价:{total:.2f}元,优惠后:{preferential_price:.2f}元")



    else:
        print(f"总金额为{total},不满5000元,暂无优惠可用")


good_list = [
    {
        "name": "商品1",
        "price": 120,
        "num": 1
    },
    {
        "name": "商品2",
        "price": 640.2,
        "num": 3
    },
    {
        "name": "商品3",
        "price": 2700,
        "num": 2
    },
    {
        "name": "商品4",
        "price": 32,
        "num": 1
    },
]
coupon_list = [
    {"name": "优惠卷3", "denomination": 1000},
    {"name": "优惠卷4", "denomination": 2000},
    {"name": "优惠卷1", "denomination": 100},
    {"name": "优惠卷2", "denomination": 200},
    {"name": "优惠卷5", "denomination": 5000},
    {"name": "优惠卷6", "denomination": 8000},
]
shopping_points = {"amount": 3244}
calculate_money(good_list, coupon_list, shopping_points, 100)
