"""
11/20作业
1.数字字母和下划线
2.变量命名的规则:
    只能是数字字母下划线
    不能数字开头
    不能用关键字和保留字
3.大驼峰:AaaBbbCcc 小驼峰:aaaBbbCcc
"""

# 4
print("请输入两个要求和的数字")
num1 = float(input("请输入第一个数:"))
num2 = float(input("请输入第二个数:"))
print(f"结果为:{num1 + num2}")

# 5
print("请输入两个要相减的数字")
num3 = float(input("请输入第一个数:"))
num4 = float(input("请输入第二个数:"))
print(f"结果为:{num3 - num4}")

# 6
print(f"{'=' * 30}")
print(f"=   欢迎进入身份认证系统v1.0")
print(f"=1.登录")
print(f"=2.登出")
print(f"=3.认证")
print(f"=3.修改")
print(f"{'=' * 30}")

# 7
print("请输入你的个人信息:")
username = input("姓名:")
qq = input("qq号码:")
phone = input("手机号:")
site = input("地址:")
print(f"{'=' * 30}")
print(f"姓名:{username}")
print(f"QQ:{qq}")
print(f"手机号:{phone}")
print(f"公司地址:{site}")
