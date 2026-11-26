# 1.需求1：根据用户输入的数字，判断该数字是奇数还是偶数。
num1 = int(input("请输入一个整数:"))
if num1 % 2 == 0:
    print(f"{num1}是偶数")
else:
    print(f"{num1}是奇数")

# 2.需求2：根据用户输入的年龄，判断该用户是否已经成年（>=18，成年；否则，未成年）。

age = int(input("请输入年龄:"))
if age >= 18:
    print("成年了")
else:
    print("未成年")
# 3.需求3：根据用户输入的数字，判断该数字是正数还是负数（不考虑0）。
num2 = float(input("请输入一个数字:"))
if num2 > 0:
    print(f"{num2}是正数")
elif num2 < 0:
    print(f"{num2}是负数")
else:
    print("是0")
# 4.需求4：根据用户输入的考试分数，判断该分数是否及格了（大于等于60就是及格了）。
grade = float(input("请输入成绩:"))
if grade >= 60:
    print("及格了")
else:
    print("不及格")

"""
使用if,编写程序，实现以下功能：
从键盘获取用户名、密码
如果用户名和密码都正确(预先设定一个用户名和密码),那么就显示“欢迎进入xxx的世界”,否则提示密码或者用户名错误
"""
default_username = "admin"
default_password = "a123456"
username = input("请输入用户名:")
password = input("请输入密码:")

if default_username == username and default_password == password:
    print(f"欢迎进入{username}的世界")
else:
    print("密码或者用户名错误")

# 使用while，完成以下图形的输出
count = 20
middle = count // 2
while count > 0:
    if count > middle:
        print(f"{(middle * 2 - count) * '*'}")
    else:
        print(f"{count * '*'}")
    count -= 1
