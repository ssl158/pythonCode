from ast import While
from abc import abstractmethod, ABC
from dataclasses import dataclass

SEP = "=" * 18


@dataclass
class Book:
    """图书
    Attributes:
        name:   书名.
        stock:  书库存
    """
    name: str
    stock: int = 0

    def has_stock(self) -> bool:
        """是否有库存"""
        return self.stock > 0

    def borrow_copy(self):
        """借阅"""
        self.stock -= 1

    def return_copy(self):
        """归还"""
        self.stock += 1


class Member(ABC):
    """会员基类
    Attributes:
        card_no:卡号
        password:密码
        name:姓名
        borrowed_books:借阅书籍列表
    """

    def __init__(self, card_no: str, password: str, name: str):
        self.card_no = card_no
        self.password = password
        self.name = name
        self.borrowed_books: list[str] = []

    @abstractmethod
    def max_borrow_count(self) -> int:
        """返回当前会员可借阅的图书总数"""
        ...

    def can_borrow(self) -> bool:
        return len(self.borrowed_books) < self.max_borrow_count()

    def add_borrowed(self, book_id: str) -> None:
        if book_id in self.borrowed_books:
            print('这本书你借过了!!!')
            return
        self.borrowed_books.append(book_id)

    def remove_borrowed(self, book_id: str) -> None:
        if book_id not in self.borrowed_books:
            print("你没有这本书!!!")
            return
        self.borrowed_books.remove(book_id)


class RegularMember(Member):
    """普通会员类"""

    def max_borrow_count(self) -> int:
        return 3


class VIPMember(Member):
    """VIP会员类"""

    def __init__(self, card_no, password, name, level=1):
        super().__init__(card_no, password, name)
        self.level = level

    def max_borrow_count(self) -> int:
        return 6 + self.level


class Library:
    """管理系统类
        Attributes:
            books:书籍列表
            members:会员列表
            current_member:当前登录会员
        """

    def __init__(self, books: dict[str, Book], members: list[Member]):
        self.books = books
        self.members = members
        self.current_member: Member | None = None

    def login(self):
        """登录"""
        card_no = input("请输入卡号:")
        password = input("请输入密码:")
        for member in self.members:
            if member.card_no == card_no:
                if member.password == password:
                    self.current_member = member
                    print("登录成功")
                    return True
                else:
                    print("密码错误!!!")
                break
        else:
            print("账号不存在!!!")
        return False

    def get_book_list(self):
        """查看库存所有书籍"""
        if not self.books:
            print("暂无书籍")
            return
        print(SEP)
        for book_id, book in self.books.items():
            print(f"id: {book_id} : 书名: {book.name} 当前库存: {book.stock}本")

    def get_member_books(self):
        """查看当前登录会员的所有书籍"""
        if not self.current_member:
            print("请先登录!!!")
            return
        if not self.current_member.borrowed_books:
            print("暂无书籍")
            return
        for book_id, book in self.books.items():
            if book_id in self.current_member.borrowed_books:
                print(f"id: {book_id} : 书名: {book.name}")

    def borrow_book(self):
        """借书"""
        if not self.current_member:
            print("请先登录!!!")
            return
        if not self.current_member.can_borrow():
            print("您当前可借阅数量已达上限!!!")
            return
        self.get_book_list()
        input_book_id = input("请输入要借阅的书籍id(回车退出):")
        if not input_book_id:
            return
        for book_id, book in self.books.items():
            if book_id == input_book_id:
                if book_id not in self.current_member.borrowed_books:
                    if book.has_stock():
                        book.borrow_copy()
                        self.current_member.add_borrowed(book_id)
                        print("借阅成功")
                    else:
                        print("库存不足!!!")
                else:
                    print("你已经借过这本书了")
                break
        else:
            print("书籍不存在,请输入正确的id!!!")

    def return_book(self):
        """还书"""
        if not self.current_member:
            print("请先登录!!!")
            return
        if not self.current_member.borrowed_books:
            print("您还没有书籍")
            return
        self.get_member_books()
        input_book_id = input("请输入要归还的书籍id(回车退出):")
        if not input_book_id:
            return
        for book_id, book in self.books.items():
            if book_id == input_book_id:
                if book_id in self.current_member.borrowed_books:
                    book.return_copy()
                    self.current_member.remove_borrowed(book_id)
                    print("归还成功")
                else:
                    print("你没有借过这本书")
                break
        else:
            print("书籍不存在,请输入正确的id!!!")

    def log_out(self):
        """退出登录"""
        self.current_member = None
        self.handle_login()

    def show_menu(self):
        """登录后操作菜单"""
        print(SEP, "欢迎进入图书管理系统,请选择你的操作", SEP)
        print(f"当前会员:{self.current_member.name}")
        print("""
        1.借书
        2.还书
        3.查看我的借阅
        4.退出登录
        """)
        while True:
            instruct = input("请输入你的指令:")
            match instruct:
                case '1':
                    self.borrow_book()
                case '2':
                    self.return_book()
                case '3':
                    self.get_member_books()
                case '4':
                    self.log_out()
                    break
                case _:
                    print("请输入正确的指令!!!")

    def handle_login(self):
        """登录前操作菜单"""
        while True:
            print(SEP, "欢迎进入图书管理系统,请选择你的操作", SEP)
            print("""
                    1.登录
                    2.退出系统
                    """)
            instruct = input("请输入你的指令:").strip()
            match instruct:
                case '1':
                    if self.login():
                        self.show_menu()
                case '2':
                    print("已退出系统")
                    return
                case _:
                    print("请输入正确的指令!!!")


base_books = {
    "1": Book("Python编程：从入门到实践", 3),
    "2": Book("算法导论", 2),
    "3": Book("深入理解计算机系统", 1),
    "4": Book("数据结构与算法分析", 0),
    "5": Book("流畅的Python", 5),
    "6": Book("操作系统概念", 2),
    "7": Book("西游记", 3),
    "8": Book("水浒传", 2),
    "9": Book("红楼梦", 12),
    "10": Book("三国演义", 9),
}
base_members = [
    RegularMember("C001", "123456", "张三"),
    RegularMember("C002", "123456", "李四"),
    VIPMember("C003", "123456", "王五"),
    VIPMember("C004", "123456", "赵六", 3),
    RegularMember("C005", "654321", "孙七"),
]
ass = Library(base_books, base_members)
ass.handle_login()
