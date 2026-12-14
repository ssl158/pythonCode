name = 'asdfgh'
print(name[1: -3])

print(name[::-1])

print([i for i in range(10)])


def d1(*args, **kwargs):
    print(args)
    print(kwargs)


d1(1, 2, 3, a=3, bn=2)


def d2(a, *, b):
    print(a)
    print(b)


d2(1, b=2)


def d3(a, /, b):
    print(a)
    print(b)
