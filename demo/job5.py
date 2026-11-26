li = ["hello", 'seven', ["mon", ["h", "kelly"], 'all'], 123, 446]
print(li[2][1][1])
li[2][-1] = "ALL"
print(li)

tu = ("alex", [11, 22, {"k1": 'v1', "k2": ["age", "name"], "k3": (11, 22, 33)}, 44])

dic = {'k1': "v1", "k2": "v2", "k3": [11, 22, 33]}
# 请循环输出所有的 key
for key in dic:
    print(key)
# 请循环输出所有的 value
for value in dic.values():
    print(value)
# 请循环输出所有的 key 和 value
for key, value in dic.items():
    print(key, value)
# 请在字典中添加一个键值对， "k4":"v4"，输出添加后的字典
dic["k4"] = 'v4'
print(dic)
# 请在修改字典中 "k1" 对应的值为 "alex"，输出修改后的字典
dic["k1"] = 'alex'
print(dic)
# 请在 k3 对应的值中追加一个元素 44，输出修改后的字典
dic["k3"].append(44)
print(dic)
# 请在 k3 对应的值的第 1 个位置插入个元素 18，输出修改后的字典
dic["k3"].insert(0, 18)
print(dic)
