li = ["alex", "eric", "rain"]
# a.计算列表长度并输出
print(f"列表长度:{len(li)}")
# 列表中追加元素"seven"，并输出添加后的列表
li.append("seven")
print(f"添加后的li:{li}")
# 请在列表的第1个位置插入元素 "Tony"，并输出添加后的列表
li.insert(0, "Tony")
print(f"添加后的li:{li}")
# 请修改列表第2个位置的元素为 "Kelly"，并输出修改后的列表
li[1] = "Kelly"
print(f"修改后的li:{li}")
# 请删除列表中的元素"eric"，并输出修改后的列表
li.remove("eric")
print(f"删除后的li:{li}")
# 请删除列表中的第2个元素，并输出删除的元素的值和删除元素后的列表
del_value = li.pop(1)
print(f"删除后的li:{li};被删的值:{del_value}")
# 请删除列表中的第3个元素，并输出删除元素后的列表
del li[2]
print(f"删除后的li:{li}")
# 请删除列表中的第2至4个元素，并输出删除元素后的列表
