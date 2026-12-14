import threading


def cpu_bound():
    total = 0
    for i in range(10_000_000):
        total += i
    return total
