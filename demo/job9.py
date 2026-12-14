action_schedule = {
    ("上", "w", "W"): "角色向上移动",
    ("下", "s", "S"): "角色向下移动",
    ("左", "a", "A"): "角色向左移动",
    ("右", "d", "D"): "角色向右移动",
    ("跳", " "): "角色跳跃",
    ("攻击", "j", "J"): "角色发动攻击"
}

print("角色进入游戏")
while True:
    content = input("下一步动作:")
    if content in ("退出", "esc", "ESC"):
        print("角色退出游戏")
        break
    for key, action in action_schedule.items():
        if content in key:
            print(action)
            break
    else:
        print("错误指令")
