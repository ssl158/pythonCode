from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int

    def show_info(self) -> None:
        print(f"姓名:{self.name},年龄:{self.age}")


s1 = Student("张三", 14)
s2 = Student("李四", 24)
s1.show_info()
s2.show_info()


class Animal:
    def speak(self):
        print("动物叫")


class Dog(Animal):
    def speak(self):
        print("旺旺")


class Cat(Animal):
    def speak(self):
        print("喵喵")


class Duck(Animal):
    def speak(self):
        print("鸭子叫")


def make_sound(animal):
    return animal.speak()


make_sound(Dog())
make_sound(Cat())
make_sound(Duck())


@dataclass()
class BankAccount:
    __balance: float = 0.0

    def deposit(self, money: float):
        self.__balance += money

    def withdraw(self, money: float):
        if money > self.__balance:
            print("余额不足")
        self.__balance -= money

    def get_balance(self):
        return self.__balance


class Person:
    count = 0

    def __init__(self):
        Person.count += 1

    @staticmethod
    def get_count():
        return Person.count


@dataclass
class Employee:
    name: str
    base_pay: float

    def get_salary(self):
        return self.base_pay


@dataclass
class Manager(Employee):
    bonus: float

    def get_salary(self):
        return self.base_pay + self.bonus


m1 = Manager("张三", 9999.0, 100)
print(m1.get_salary())


class Shape:
    def area(self):
        print("Shape_area...")

    def info(self):
        self.area()
        print("Shape_info...")


class Rectangle(Shape):
    def area(self):
        print("Rectangle_area...")


class Circle(Shape):
    def area(self):
        print("Circle_area...")


r = Rectangle()
c = Circle()

r.info()
c.info()
