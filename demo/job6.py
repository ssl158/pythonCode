# 定义一个函数，能够输出自己的姓名和年龄，并且调用这个函数让它执行
def message():
    name = input("请输入你的姓名:")
    age = input("请输入你的年龄:")
    print(f"你的姓名是{name},年龄{age}岁")


# message()


# 定义一个函数，完成前2个数进行加法运算，然后对第3个数进行减法运算，然后调用这个函数
def calculate(num1, num2, num3):
    return num1 + num2 - num3


print(calculate(1, 5, 3))


# 定义一个函数，完成九九乘法表
def multiplication_table():
    for i in range(1, 10):
        for j in range(1, i + 1):
            print(f"{j}*{i}={i * j}", end="\t")
        print('')


multiplication_table()


# 请用函数实现一个判断用户输入的年份是否是闰年的程序
def is_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(f"{year}是闰年")
    else:
        print(f"{year}是平年")


is_leap_year(2024)
