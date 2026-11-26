def a(item, li=[]):
    li.append(item)
    return li


print(a(1))
print(a(2))
print(a(3))


def d1():
    print('a')


def d2(item1, *, item2):
    print(f"item1:{item1}")
    print(f"item2:{item2}")


d2(1, item2=2)


def d3(*args, **kwargs):
    print(kwargs, type(kwargs).__name__)
    print(args, type(args).__name__)


d3(32, 12, a=1, b=2, c=3)
