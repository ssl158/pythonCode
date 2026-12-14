# def is_pass(score):
#     def _pass(lis):
#         def estimate(x):
#             if x >= score:
#                 return f"{x}:及格"
#             else:
#                 return f"{x}:不及格"
#
#         return list(map(estimate, lis))
#
#     return _pass
#
#
# lis1 = [32, 12, 83, 62, 23, 90, 60]
# res = is_pass(60)
# print(res(lis1))

# scores = {"小明": 88, "小c红": 95, "小a刚": 78}
# top = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
# print(top)  # [('小红', 95), ('小明', 88)]

# a = {
#     "name": input("姓名:"),
#     "age": input("年龄:")
# }

# print(a)
# import time
#
#
# def process_one():
#     time.sleep(1)
#
#
# while True:
#     try:
#         process_one()
#         print("进行中___")
#     except:  # 裸 except，这里是问题的根源
#         print("发生了一个异常，但被吞掉了（包括Ctrl+C）")
#         # 实际代码中可能还有 continue 或 pass
# class A:
#     def __init__(self, name):
#         self.__name = name
#
#
# a = A("张三")
#
# print(a._A__name)

# try:
#     print(a.__name)
# except Exception as e:
#     print(f"{type(e).__name__}:{e}")

# while True:
#     print(1)
#     return
#
# for i in range(12):
#     print(i)
#     return

from decimal import Decimal


def a(c: Decimal):
    print(c)


a(Decimal("12"))
