class GradeSystem:
    def __init__(self) -> None:
        self.grading_data = []

    def add_grade(self):
        """添加学生成绩"""
        print("== 添加学生成绩 ==")
        name = input("学生姓名:")
        for grade in self.grading_data:
            if name == grade["name"]:
                print("学生已存在,不可重复添加")
                return
        chinese_grade = input("语文成绩:")
        mathematic_grade = input("数学成绩:")
        english_grade = input("英语成绩:")
        self.grading_data.append(
            {
                "name": name,
                "chinese_grade": chinese_grade,
                "mathematic_grade": mathematic_grade,
                "english_grade": english_grade,
            }
        )
        print("学生成绩添加成功")
        print(self.grading_data[-1])

    def updata_grade(self):
        print("== 修改学生成绩 ==")
        name = input("学生姓名:")
        for grade in self.grading_data:
            if name == grade["name"]:
                target_data = grade
                break
        else:
            print("学生不存在")
            return
        print(f"现成绩{target_data}")
        chinese_grade = input("新语文成绩:")
        mathematic_grade = input("新数学成绩:")
        english_grade = input("新英语成绩:")
        target_data["chinese_grade"] = chinese_grade
        target_data["mathematic_grade"] = mathematic_grade
        target_data["english_grade"] = english_grade
        print("学生成绩修改成功")
        print(self.grading_data)
        print(f"修改后的成绩{target_data}")

    def del_grade(self):
        print("== 删除学生成绩 ==")
        name = input("学生姓名:")
        for i, grade in enumerate(self.grading_data):
            if name == grade["name"]:
                stu_index = i
                break
        else:
            print("学生不存在")
            return
        del_stu = self.grading_data.pop(stu_index)
        print(f"{del_stu}已被删除")

    def get_target_grade(self):
        print("== 查找指定学生成绩 ==")
        name = input("学生姓名:")
        for grade in self.grading_data:
            if name == grade["name"]:
                target_data = grade
                break
        else:
            print("学生不存在")
            return
        for k, v in target_data.items():
            print(f"{k}:{v}")

    def get_grade(self):
        print("== 查找全部学生成绩 ==")
        if not self.grading_data:
            print("暂无学生成绩")
        else:
            print(self.grading_data)


g = GradeSystem()

while True:
    print("""
    ==============================
    请输入要执行的功能:
    1. 添加学生成绩
    2. 修改学生成绩
    3. 删除学生成绩
    4. 查询指定学生成绩
    5. 展示全部学生成绩
    """)
    instruct = int(input("请输入:"))
    match instruct:
        case 1:
            g.add_grade()
        case 2:
            g.updata_grade()
        case 3:
            g.del_grade()
        case 4:
            g.get_target_grade()
        case 5:
            g.get_grade()
        case _:
            print("已退出")
            break
