"""
发牌游戏
三个人
1-10是自身数字
J,Q,K是0.5
"""

import random

# 牌库
deck = []


def initialize():
    """初始化"""
    for i in range(1, 11):
        for _ in range(4):
            deck.append(i)
    for i in ["J", "Q", "K"]:
        for _ in range(4):
            deck.append(i)


# 玩家字典
user_list = {"玩家1": [], "玩家2": [], "玩家3": []}

# 游戏开始提示
call_word = """
==============================
欢迎来到纸牌游戏
    1: 开始游戏
    0: 退出游戏
"""


def open():
    """初始发牌"""
    for user in user_list.values():
        user.clear()
        for _ in range(2):
            rand = random.randrange(0, len(deck))
            card = deck.pop(rand)
            user.append(card)


def amount(li):
    """计算总金额"""
    sum = 0
    for c in li:
        if c == "J" or c == "Q" or c == "K":
            sum += 0.5
        else:
            sum += c
    return sum


def good():
    """游戏开始函数"""
    print(call_word)
    start = input("请输入:")
    if start == "1":
        print("游戏开始")
        initialize()
        open()
        for user, property in user_list.items():
            print(f"{user}的牌:{property}")
        # 统计每名玩家总数
        result = {"玩家1": 0.0, "玩家2": 0.0, "玩家3": 0.0}
        # 游戏过程
        for user, property in user_list.items():
            print("================================")
            print(f"当前玩家:{user}")
            while True:
                print(f"你的手牌:{property}")
                print("是否抽牌?")
                print("1:抽牌,2:结束")
                select = input("请输入:")
                if select == "1":
                    # 抽牌
                    rand = random.randrange(0, len(deck))
                    card = deck.pop(rand)
                    property.append(card)
                    # 计算总金额

                    if amount(property) > 21:
                        print("你的点数大于21了,你输了!!!")
                        result[user] = -1
                        break
                elif select == "2":
                    result[user] = amount(property)
                    break
                else:
                    print("请正确输入!!!")
        print("================================")
        # 统计结果
        print(f"结果:{result}")
        ordered = sorted(result, key=result.__getitem__, reverse=True)
        if result[ordered[0]] == result[ordered[1]]:
            print("没有人获胜")
        else:
            print(f"获胜者是:{ordered[0]},金额:{result[ordered[0]]}")

        print("================================")
        print("1:在玩一次,2:结束")
        inquiry = input("请输入:")
        if inquiry == "1":
            good()
        else:
            print("游戏结束")


good()
